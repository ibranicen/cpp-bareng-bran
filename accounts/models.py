from django.db import models
from django.contrib.auth.models import User

# Create your models here.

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

