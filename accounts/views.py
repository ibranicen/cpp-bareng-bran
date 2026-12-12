from datetime import timedelta
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count
from django.utils import timezone

from .forms import WhitelistRegisterForm
from .models import (
    AllowedEmail,
    DeveloperProfile,
    MemberActivity,
    UserProfile,
    image_to_base64,
)
from courses.models import Lesson, LessonProgress


def get_rank_info(rank):
    if rank == 1:
        return {
            'label': 'Super Code',
            'icon': '👑',
            'badge_class': 'bg-amber-400/20 text-amber-300 border-amber-400/50',
        }
    elif rank == 2:
        return {
            'label': 'Master Code',
            'icon': '💎',
            'badge_class': 'bg-cyan-400/20 text-cyan-300 border-cyan-400/50',
        }
    elif rank == 3:
        return {
            'label': 'General Code',
            'icon': '⚔️',
            'badge_class': 'bg-orange-400/20 text-orange-300 border-orange-400/50',
        }
    elif 4 <= rank <= 8:
        return {
            'label': 'Medium Coder',
            'icon': '💻',
            'badge_class': 'bg-indigo-400/20 text-indigo-300 border-indigo-400/40',
        }
    else:
        return {
            'label': 'Beginner Coder',
            'icon': '🌱',
            'badge_class': 'bg-slate-700/60 text-slate-300 border-slate-600',
        }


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
def edit_profile_view(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        bio = request.POST.get('bio', '').strip()[:160]
        avatar_file = request.FILES.get('avatar')

        request.user.first_name = first_name
        request.user.save()
        profile.bio = bio

        if avatar_file:
            if avatar_file.size > 2 * 1024 * 1024:  # Batas 2 MB
                messages.error(request, 'Ukuran foto maksimal 2 MB.')
                return redirect('edit_profile')
            converted = image_to_base64(avatar_file, max_size=(300, 300))
            if converted:
                profile.avatar_base64 = converted
            else:
                messages.error(request, 'Format foto tidak didukung. Gunakan JPG atau PNG.')
                return redirect('edit_profile')

        profile.save()
        messages.success(request, 'Profil berhasil diperbarui!')
        return redirect('edit_profile')

    return render(request, 'edit_profile.html', {'profile': profile})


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
        MemberActivity.objects.select_related('user', 'user__profile')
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
        profile = getattr(record.user, 'profile', None)

        top_members.append({
            'user': record.user,
            'display_name': record.user.first_name or record.user.username,
            'avatar': profile.avatar_base64 if profile else '',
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

    # Pasang peringkat & pangkat otomatis
    my_rank = None
    for idx, member in enumerate(top_members, start=1):
        rank_info = get_rank_info(idx)
        member['rank'] = idx
        member['rank_label'] = rank_info['label']
        member['rank_icon'] = rank_info['icon']
        member['rank_class'] = rank_info['badge_class']

        if member['user'].id == request.user.id:
            my_rank = member

    return render(request, 'dashboard.html', {
        'total_lessons': total_lessons,
        'completed_count': completed_count,
        'progress_percent': progress_percent,
        'dev_profile': dev_profile,
        'top_members': top_members[:15],
        'my_rank': my_rank,
    })