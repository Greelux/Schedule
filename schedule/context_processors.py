from django.utils import timezone
from .models import Lesson

PYTHON_WEEKDAY_TO_DAY = {
    0: Lesson.MONDAY,
    1: Lesson.TUESDAY,
    2: Lesson.WEDNESDAY,
    3: Lesson.THURSDAY,
    4: Lesson.FRIDAY,
    5: Lesson.SATURDAY,
    6: Lesson.SUNDAY,
}


def today_schedule(request):
    now = timezone.localtime()
    today_key = PYTHON_WEEKDAY_TO_DAY[now.weekday()]

    lessons = Lesson.objects.filter(day=today_key).select_related('subject', 'teacher')
    current_lesson = lessons.filter(
        start_time__lte=now.time(),
        end_time__gte=now.time(),
        is_cancelled=False,
    ).first()

    return {
        'sidebar_today_lessons': lessons,
        'sidebar_current_lesson': current_lesson,
    }
