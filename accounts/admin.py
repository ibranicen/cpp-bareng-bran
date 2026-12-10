from django.contrib import admin
from .models import AllowedEmail, DeveloperProfile

@admin.register(AllowedEmail)
class AllowedEmailAdmin(admin.ModelAdmin):
    list_display = ('email', 'is_active', 'added_at')
    search_fields = ('email',)
    list_filter = ('is_active',)

@admin.register(DeveloperProfile)
class DeveloperProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'updated_at')