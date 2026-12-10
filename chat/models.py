from django.db import models
from django.contrib.auth.models import User


class ChatMessage(models.Model):
    ROOM_CHOICES = [
        ('umum', 'Obrolan Umum'),
        ('tanya-coding', 'Tanya Coding C++'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='chat_messages')
    room = models.CharField(max_length=30, choices=ROOM_CHOICES, default='umum')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"[{self.room}] {self.user.username}: {self.message[:40]}"