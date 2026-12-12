from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import WhitelistRegisterForm
from .models import AllowedEmail, DeveloperProfile, MemberActivity
from courses.models import Lesson, LessonProgress
from datetime import timedelta
from django.db.models import Count
from django.utils import timezone

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = WhitelistRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Selamat datang, {user.username}! Akun berhasil dibuat.")
            return redirect('dashboard')
    else:
        form = WhitelistRegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')

        # Cari user berdasarkan email
        user_obj = User.objects.filter(email__iexact=email).first()

        if user_obj:
            # Cek apakah email masih aktif di whitelist (Admin/Superuser bebas masuk)
            is_allowed = (
                user_obj.is_superuser
                or user_obj.is_staff
                or AllowedEmail.objects.filter(email__iexact=email, is_active=True).exists()
            )

            if not is_allowed:
                messages.error(request, "Akses untuk email ini telah dinonaktifkan oleh admin.")
                return render(request, 'accounts/login.html')

            user = authenticate(request, username=user_obj.username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')

        messages.error(request, "Email atau password salah.")

    return render(request, 'accounts/login.html')


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.info(request, "Kamu berhasil logout.")
    return redirect('login')

@login_required
def dashboard_view(request):
    total_lessons = Lesson.objects.count()
    completed_count = LessonProgress.objects.filter(user=request.user, is_completed=True).count()
    progress_percent = int((completed_count / total_lessons) * 100) if total_lessons > 0 else 0

    dev_profile = DeveloperProfile.objects.first()

    # Hitung jumlah materi selesai per user
    lesson_counts = dict(
        LessonProgress.objects.filter(is_completed=True)
        .values('user_id')
        .annotate(total=Count('id'))
        .values_list('user_id', 'total')
    )

    # Syarat sering aktif: aktif dalam 7 hari terakhir
    batas_aktif = timezone.now() - timedelta(days=7)
    active_records = (
        MemberActivity.objects.select_related('user')
        .filter(
            user__is_staff=False,
            user__is_superuser=False,
            last_active__gte=batas_aktif,
        )
    )

    top_members = []
    for record in active_records:
        materi_selesai = lesson_counts.get(record.user_id, 0)
        total_score = (materi_selesai * 20) + record.activity_points + record.extra_score

        top_members.append({
            'user': record.user,
            'total_score': total_score,
            'materi_selesai': materi_selesai,
            'active_days': record.active_days,
            'last_active': record.last_active,
        })

    # Urutkan: skor tertinggi -> hari aktif terbanyak -> terakhir aktif terbaru
    top_members.sort(
        key=lambda m: (m['total_score'], m['active_days'], m['last_active']),
        reverse=True,
    )

    return render(request, 'dashboard.html', {
        'total_lessons': total_lessons,
        'completed_count': completed_count,
        'progress_percent': progress_percent,
        'dev_profile': dev_profile,
        'top_members': top_members[:5],
    })