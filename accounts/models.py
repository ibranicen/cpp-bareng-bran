from django.db import models
from django.contrib.auth.models import User
import base64
from io import BytesIO
from PIL import Image

# Create your models here.

def image_to_base64(image_file, max_size=(400, 400)):
    """Kompres foto JPG/PNG ke JPEG ringan lalu ubah jadi Base64 Data URI."""
    try:
        img = Image.open(image_file)
        if img.mode in ('RGBA', 'P'):
            img = img.convert('RGB')
        img.thumbnail(max_size, Image.Resampling.LANCZOS)
        buffer = BytesIO()
        img.save(buffer, format='JPEG', quality=80, optimize=True)
        encoded = base64.b64encode(buffer.getvalue()).decode('utf-8')
        return f"data:image/jpeg;base64,{encoded}"
    except Exception:
        return None

class AllowedEmail(models.Model):
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email

class DeveloperProfile(models.Model):
    name = models.CharField(max_length=100, default="Bran")
    role = models.CharField(max_length=120, default="Developer & Instruktur C++")
    bio = models.TextField(
        default="Halo! Saya Ibrani ,ya teman tercintaan kalian yang buat platform C++ Bareng Bran. Di sini kita belajar C++ dari nol dengan bahasa santai, praktik langsung, dan project nyata."
    )
    photo = models.ImageField(upload_to='developer_profile/', blank=True, null=True)
    skills = models.CharField(
        max_length=255,
        default="C++, Python, Django, Algoritma, CTF",
        help_text="Pisahkan dengan koma, misal: C++, Python, Django"
    )
    github_url = models.URLField(blank=True, null=True)
    instagram_url = models.URLField(blank=True, null=True)
    youtube_url = models.URLField(blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    photo_base64 = models.TextField(blank=True, default='', editable=False)

    def save(self, *args, **kwargs):
        if self.photo:
            converted = image_to_base64(self.photo, max_size=(400, 400))
            if converted:
                self.photo_base64 = converted
                self.photo = None  # Tidak perlu simpan file ke disk Railway
        super().save(*args, **kwargs)

    @property
    def avatar_url(self):
        return self.photo_base64 or ''

    def get_skills_list(self):
        return [s.strip() for s in self.skills.split(',') if s.strip()]

    def __str__(self):
        return f"{self.name} - {self.role}"

class MemberActivity(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='activity')
    active_days = models.PositiveIntegerField(default=0)
    activity_points = models.PositiveIntegerField(default=0)
    extra_score = models.PositiveIntegerField(
        default=0,
        help_text="Skor tambahan dari Challenge C++ / nilai Project Akhir"
    )
    last_active_date = models.DateField(blank=True, null=True)
    last_active = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} ({self.active_days} hari aktif)"

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.CharField(max_length=160, blank=True, default='')
    avatar_base64 = models.TextField(blank=True, default='')

    # Penanda ID terakhir yang sudah dibuka user (untuk titik merah)
    last_seen_chat_id = models.PositiveIntegerField(default=0)
    last_seen_lesson_id = models.PositiveIntegerField(default=0)
    last_seen_project_id = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"Profil {self.user.username}"