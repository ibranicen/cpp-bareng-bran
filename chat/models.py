from django.db import models
from django.contrib.auth.models import User


class ChatMessage(models.Model):
    ROOM_CHOICES = [
        ('umum', 'Obrolan Umum'),
        ('tanya-coding', 'Tanya Coding C++'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    room = models.CharField(max_length=50, choices=ROOM_CHOICES, default='umum')
    message = models.TextField(blank=True, default='')
    sticker = models.CharField(max_length=50, blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        isi = f"[Stiker: {self.sticker}]" if self.sticker else self.message[:30]
        return f"#{self.room} - {self.user.username}: {isi}"