from django.contrib import admin
from .models import Challenge, TestCase, ChallengeSubmission

class TestCaseInline(admin.TabularInline):
    model = TestCase
    extra = 2

@admin.register(Challenge)
class ChallengeAdmin(admin.ModelAdmin):
    list_display = ('title', 'lesson')
    inlines = [TestCaseInline]

@admin.register(ChallengeSubmission)
class ChallengeSubmissionAdmin(admin.ModelAdmin):
    list_display = ('user', 'challenge', 'passed', 'submitted_at')
    list_filter = ('passed', 'challenge')