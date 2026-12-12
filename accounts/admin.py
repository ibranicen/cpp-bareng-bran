from django.contrib import admin
from .models import AllowedEmail, DeveloperProfile, MemberActivity

@admin.register(AllowedEmail)
class AllowedEmailAdmin(admin.ModelAdmin):
    list_display = ('email', 'is_active', 'added_at')
    search_fields = ('email',)
    list_filter = ('is_active',)

@admin.register(DeveloperProfile)
class DeveloperProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'updated_at')

@admin.register(MemberActivity)
class MemberActivityAdmin(admin.ModelAdmin):
    list_display = ('user', 'active_days', 'activity_points', 'extra_score', 'last_active')
    search_fields = ('user__username', 'user__email')