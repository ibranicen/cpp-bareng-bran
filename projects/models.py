from django.db import models
from django.contrib.auth.models import User

class FinalProject(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    requirements = models.TextField(help_text="Kriteria penilaian project akhir")

    def __str__(self):
        return self.title


class ProjectSubmission(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Menunggu Review'),
        ('REVISION', 'Perlu Revisi'),
        ('REVIEWED', 'Selesai Dinilai'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    project = models.ForeignKey(FinalProject, on_delete=models.CASCADE)
    code_text = models.TextField(blank=True, help_text="Paste kode C++ di sini")
    code_file = models.FileField(upload_to='project_submissions/', blank=True, null=True)
    
    # Kolom khusus penilaian darimu
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    score = models.PositiveIntegerField(null=True, blank=True, help_text="Nilai 0 - 100")
    feedback = models.TextField(blank=True, help_text="Catatan review untuk peserta")
    
    submitted_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.project.title} [{self.status}]"