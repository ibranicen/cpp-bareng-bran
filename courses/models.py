from django.db import models
from django.contrib.auth.models import User
from urllib.parse import urlparse, parse_qs

class Module(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.order}. {self.title}"


class Lesson(models.Model):
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    video_embed_url = models.URLField(
        blank=True,
        null=True,
        help_text="Gunakan URL embed, misal: https://www.youtube.com/embed/ID_VIDEO"
    )
    content_markdown = models.TextField(help_text="Tulis materi teks dan contoh kode C++ di sini")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.module.title} - {self.title}"

    def get_embed_url(self):
        if not self.video_embed_url:
            return ""
        url = self.video_embed_url.strip()
        parsed = urlparse(url)
        host = parsed.netloc.lower()

        if 'youtu.be' in host:
            video_id = parsed.path.lstrip('/').split('/')[0]
            if video_id:
                return f"https://www.youtube.com/embed/{video_id}"

        if 'youtube.com' in host:
            if parsed.path.startswith('/embed/'):
                return url
            if parsed.path == '/watch':
                video_id = parse_qs(parsed.query).get('v', [None])[0]
                if video_id:
                    return f"https://www.youtube.com/embed/{video_id}"
            if parsed.path.startswith('/shorts/'):
                video_id = parsed.path.split('/shorts/')[1].split('/')[0]
                if video_id:
                    return f"https://www.youtube.com/embed/{video_id}"

        return url

class LessonProgress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    is_completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ('user', 'lesson')

    def __str__(self):
        return f"{self.user.username} - {self.lesson.title}"