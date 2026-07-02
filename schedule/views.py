from collections import OrderedDict
from django.db.models import Count
from django.shortcuts import get_object_or_404, render
from django.http import Http404

from .models import Lesson, Teacher

DAYS = OrderedDict(Lesson.DAY_CHOICES)


def home(request):
    return render(request, 'schedule/home.html', {
        'group_name': 'Python Web P35',
        'current_week': '',
        'days': DAYS,
    })


def week_schedule(request):
    schedule_by_day = []
    for day_key, day_name in DAYS.items():
        lessons = Lesson.objects.filter(day=day_key).select_related('subject', 'teacher')
        schedule_by_day.append({
            'key': day_key,
            'name': day_name,
            'lessons': lessons,
        })

    return render(request, 'schedule/week_schedule.html', {
        'schedule_by_day': schedule_by_day,
    })


def day_schedule(request, day):
    if day not in DAYS:
        raise Http404('Такого дня тижня не існує')

    lessons = Lesson.objects.filter(day=day).select_related('subject', 'teacher')
    return render(request, 'schedule/day_schedule.html', {
        'day_key': day,
        'day_name': DAYS[day],
        'lessons': lessons,
    })


def lesson_detail(request, pk):
    lesson = get_object_or_404(
        Lesson.objects.select_related('subject', 'teacher'),
        pk=pk,
    )
    return render(request, 'schedule/lesson_detail.html', {'lesson': lesson})


def teachers(request):
    teacher_list = Teacher.objects.annotate(lesson_count=Count('lessons')).prefetch_related('lessons__subject')

    rows = []
    for teacher in teacher_list:
        subjects = sorted({lesson.subject.title for lesson in teacher.lessons.all()})
        rows.append({
            'teacher': teacher,
            'subjects': subjects,
            'lesson_count': teacher.lesson_count,
        })

    return render(request, 'schedule/teachers.html', {'rows': rows})
