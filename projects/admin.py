from django.contrib import admin
from .models import FinalProject, ProjectSubmission

admin.site.register(FinalProject)

@admin.register(ProjectSubmission)
class ProjectSubmissionAdmin(admin.ModelAdmin):
    list_display = ('user', 'project', 'status', 'score', 'submitted_at')
    list_filter = ('status', 'project')
    search_fields = ('user__username', 'user__email')