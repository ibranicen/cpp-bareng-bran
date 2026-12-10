from django.contrib import admin
from .models import ChatMessage


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('user', 'room', 'message', 'created_at')
    list_filter = ('room', 'created_at')
    search_fields = ('user__username', 'message')