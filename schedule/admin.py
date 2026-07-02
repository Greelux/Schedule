from django.contrib import admin
from .models import Lesson, Subject, Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('full_name',)
    search_fields = ('full_name',)


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title',)


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('day', 'subject', 'teacher', 'classroom', 'start_time', 'end_time', 'is_cancelled')
    list_filter = ('day', 'is_cancelled', 'teacher')
    search_fields = ('subject__title', 'teacher__full_name', 'classroom')
