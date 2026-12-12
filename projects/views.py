import os
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import FinalProject, ProjectSubmission
from accounts.models import UserProfile


def is_developer(user):
    return user.is_superuser or user.is_staff


@login_required
def project_list_view(request):
    """Menampilkan semua daftar task project akhir."""
    projects = FinalProject.objects.all().order_by('id')

    # Tandai semua project terbaru sudah dilihat (hilangkan titik merah)
    latest_project = FinalProject.objects.order_by('-id').first()
    if latest_project:
        UserProfile.objects.update_or_create(
            user=request.user,
            defaults={'last_seen_project_id': latest_project.id}
        )

    # Ambil kiriman terbaru user untuk tiap project
    user_submissions = {}
    for sub in ProjectSubmission.objects.filter(user=request.user).order_by('submitted_at'):
        user_submissions[sub.project_id] = sub

    project_items = [
        {'project': proj, 'latest_submission': user_submissions.get(proj.id)}
        for proj in projects
    ]

    pending_review_count = (
        ProjectSubmission.objects.filter(status='PENDING').count()
        if is_developer(request.user) else 0
    )

    return render(request, 'projects/project_list.html', {
        'project_items': project_items,
        'pending_review_count': pending_review_count,
    })


@login_required
def project_detail_view(request, project_id):
    """Detail 1 task project + form submit kode C++ / upload file."""
    project = get_object_or_404(FinalProject, id=project_id)

    # Jika user langsung membuka project baru lewat link, perbarui catatan terakhir dilihat
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if project.id > profile.last_seen_project_id:
        profile.last_seen_project_id = project.id
        profile.save(update_fields=['last_seen_project_id'])

    if request.method == 'POST':
        code_text = request.POST.get('code_text', '').strip()
        code_file = request.FILES.get('code_file')

        if not code_text and not code_file:
            messages.error(request, "Tempel kode C++ atau unggah file terlebih dahulu.")
            return redirect('project_detail', project_id=project.id)

        if code_file:
            allowed_ext = ('.cpp', '.h', '.hpp', '.txt', '.zip')
            ext = os.path.splitext(code_file.name)[1].lower()
            if ext not in allowed_ext:
                messages.error(request, "Format file hanya boleh .cpp, .h, .txt, atau .zip.")
                return redirect('project_detail', project_id=project.id)
            if code_file.size > 5 * 1024 * 1024:
                messages.error(request, "Ukuran file maksimal 5 MB.")
                return redirect('project_detail', project_id=project.id)

        ProjectSubmission.objects.create(
            user=request.user,
            project=project,
            code_text=code_text,
            code_file=code_file,
            status='PENDING',
        )
        messages.success(request, "Project berhasil dikirim! Tunggu review & nilai dari Developer.")
        return redirect('project_detail', project_id=project.id)

    my_submissions = ProjectSubmission.objects.filter(
        user=request.user, project=project
    ).order_by('-submitted_at')

    return render(request, 'projects/project_detail.html', {
        'project': project,
        'my_submissions': my_submissions,
    })


@login_required
def project_create_view(request):
    """Khusus Developer untuk menambah task project baru langsung dari web."""
    if not is_developer(request.user):
        messages.error(request, "Hanya Developer yang bisa membuat task project.")
        return redirect('project_list')

    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        requirements = request.POST.get('requirements', '').strip()

        if not title or not description or not requirements:
            messages.error(request, "Semua kolom task project wajib diisi.")
            return redirect('project_list')

        FinalProject.objects.create(
            title=title,
            description=description,
            requirements=requirements,
        )
        messages.success(request, f"Task project '{title}' berhasil ditambahkan!")

    return redirect('project_list')


@login_required
def review_dashboard_view(request):
    """Panel Developer untuk melihat daftar kiriman peserta."""
    if not is_developer(request.user):
        messages.error(request, "Halaman ini khusus Developer.")
        return redirect('project_list')

    status_filter = request.GET.get('status', 'ALL')
    submissions = ProjectSubmission.objects.select_related('user', 'project').order_by('-submitted_at')

    if status_filter in ('PENDING', 'REVISION', 'REVIEWED'):
        submissions = submissions.filter(status=status_filter)

    counts = {
        'all': ProjectSubmission.objects.count(),
        'pending': ProjectSubmission.objects.filter(status='PENDING').count(),
        'revision': ProjectSubmission.objects.filter(status='REVISION').count(),
        'reviewed': ProjectSubmission.objects.filter(status='REVIEWED').count(),
    }

    return render(request, 'projects/review_dashboard.html', {
        'submissions': submissions,
        'status_filter': status_filter,
        'counts': counts,
    })


@login_required
def review_detail_view(request, submission_id):
    """Halaman Developer untuk membaca kode peserta, memberi nilai & feedback."""
    if not is_developer(request.user):
        messages.error(request, "Halaman ini khusus Developer.")
        return redirect('project_list')

    submission = get_object_or_404(
        ProjectSubmission.objects.select_related('user', 'project'),
        id=submission_id,
    )

    if request.method == 'POST':
        status = request.POST.get('status', 'PENDING')
        score_raw = request.POST.get('score', '').strip()
        feedback = request.POST.get('feedback', '').strip()

        if status not in ('PENDING', 'REVISION', 'REVIEWED'):
            messages.error(request, "Status tidak valid.")
            return redirect('review_detail', submission_id=submission.id)

        score = None
        if score_raw != '':
            try:
                score = int(score_raw)
                if not (0 <= score <= 100):
                    raise ValueError
            except ValueError:
                messages.error(request, "Nilai harus angka bulat antara 0 sampai 100.")
                return redirect('review_detail', submission_id=submission.id)

        submission.status = status
        submission.score = score
        submission.feedback = feedback
        submission.save()

        messages.success(request, f"Penilaian untuk {submission.user.username} tersimpan!")
        return redirect('review_dashboard')

    # Preview isi file otomatis kalau peserta unggah .cpp / .h / .txt
    file_preview = ""
    if submission.code_file:
        ext = os.path.splitext(submission.code_file.name)[1].lower()
        if ext in ('.cpp', '.h', '.hpp', '.txt'):
            try:
                with submission.code_file.open('rb') as f:
                    file_preview = f.read(100_000).decode('utf-8', errors='replace')
            except OSError:
                file_preview = ""

    return render(request, 'projects/review_detail.html', {
        'submission': submission,
        'file_preview': file_preview,
    })