import markdown
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Module, Lesson, LessonProgress
from challenges.models import ChallengeSubmission
from accounts.models import UserProfile

@login_required
def course_list_view(request):
    modules = Module.objects.prefetch_related('lessons').all()
    completed_ids = set(
        LessonProgress.objects.filter(user=request.user, is_completed=True)
        .values_list('lesson_id', flat=True)
    )

    total_lessons = Lesson.objects.count()
    completed_count = len(completed_ids)
    progress_percent = int((completed_count / total_lessons) * 100) if total_lessons > 0 else 0

    # Tandai semua materi terbaru sudah dilihat (hilangkan titik merah)
    latest_lesson = Lesson.objects.order_by('-id').first()
    if latest_lesson:
        UserProfile.objects.update_or_create(
            user=request.user,
            defaults={'last_seen_lesson_id': latest_lesson.id}
        )

    context = {
        'modules': modules,
        'completed_ids': completed_ids,
        'total_lessons': total_lessons,
        'completed_count': completed_count,
        'progress_percent': progress_percent,
    }
    return render(request, 'courses/course_list.html', context)


@login_required
def lesson_detail_view(request, slug):
    lesson = get_object_or_404(Lesson.objects.select_related('module'), slug=slug)

    # Jika user langsung membuka materi baru lewat link, perbarui catatan terakhir dilihat
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if lesson.id > profile.last_seen_lesson_id:
        profile.last_seen_lesson_id = lesson.id
        profile.save(update_fields=['last_seen_lesson_id'])

    # Render Markdown menjadi HTML (mendukung blok kode & tabel)
    content_html = markdown.markdown(
        lesson.content_markdown,
        extensions=['fenced_code', 'tables', 'nl2br']
    )

    # Cek apakah user sudah menyelesaikan materi ini
    progress = LessonProgress.objects.filter(user=request.user, lesson=lesson).first()
    is_completed = progress.is_completed if progress else False

    # Cari materi sebelumnya & selanjutnya berdasarkan urutan Module lalu Lesson
    all_lessons = list(Lesson.objects.select_related('module').order_by('module__order', 'order'))
    current_idx = next((i for i, item in enumerate(all_lessons) if item.id == lesson.id), 0)
    prev_lesson = all_lessons[current_idx - 1] if current_idx > 0 else None
    next_lesson = all_lessons[current_idx + 1] if current_idx < len(all_lessons) - 1 else None

    # Ambil challenge, status lulus, dan kode terakhir yang pernah dikirim user
    challenge = getattr(lesson, 'challenge', None)
    challenge_passed = False
    initial_code = ""
    if challenge:
        challenge_passed = ChallengeSubmission.objects.filter(
            user=request.user, challenge=challenge, passed=True
        ).exists()
        last_sub = ChallengeSubmission.objects.filter(
            user=request.user, challenge=challenge
        ).order_by('-submitted_at').first()
        initial_code = last_sub.submitted_code if last_sub else challenge.starter_code

    context = {
        'lesson': lesson,
        'content_html': content_html,
        'is_completed': is_completed,
        'prev_lesson': prev_lesson,
        'next_lesson': next_lesson,
        'challenge': challenge,
        'challenge_passed': challenge_passed,
        'initial_code': initial_code,
    }
    return render(request, 'courses/lesson_detail.html', context)


@login_required
def toggle_lesson_complete(request, slug):
    if request.method == 'POST':
        lesson = get_object_or_404(Lesson, slug=slug)
        progress, created = LessonProgress.objects.get_or_create(
            user=request.user,
            lesson=lesson
        )
        progress.is_completed = not progress.is_completed
        progress.completed_at = timezone.now() if progress.is_completed else None
        progress.save()
    return redirect('lesson_detail', slug=slug)