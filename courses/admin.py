from django.contrib import admin
from .models import Module, Lesson, LessonProgress

@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ('order', 'title')

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'module', 'order')
    list_filter = ('module',)
    prepopulated_fields = {'slug': ('title',)}

admin.site.register(LessonProgress)