from django.db import models


class Teacher(models.Model):
    full_name = models.CharField(max_length=120, verbose_name='ПІБ викладача')

    class Meta:
        ordering = ['full_name']
        verbose_name = 'Викладач'
        verbose_name_plural = 'Викладачі'

    def __str__(self):
        return self.full_name


class Subject(models.Model):
    title = models.CharField(max_length=120, verbose_name='Назва предмета')

    class Meta:
        ordering = ['title']
        verbose_name = 'Предмет'
        verbose_name_plural = 'Предмети'

    def __str__(self):
        return self.title


class Lesson(models.Model):
    MONDAY = 'monday'
    TUESDAY = 'tuesday'
    WEDNESDAY = 'wednesday'
    THURSDAY = 'thursday'
    FRIDAY = 'friday'
    SATURDAY = 'saturday'
    SUNDAY = 'sunday'

    DAY_CHOICES = [
        (MONDAY, 'Понеділок'),
        (TUESDAY, 'Вівторок'),
        (WEDNESDAY, 'Середа'),
        (THURSDAY, 'Четвер'),
        (FRIDAY, "П'ятниця"),
        (SATURDAY, 'Субота'),
        (SUNDAY, 'Неділя'),
    ]

    day = models.CharField(max_length=20, choices=DAY_CHOICES, verbose_name='День тижня')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='lessons', verbose_name='Предмет')
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='lessons', verbose_name='Викладач')
    classroom = models.CharField(max_length=30, verbose_name='Аудиторія')
    start_time = models.TimeField(verbose_name='Початок')
    end_time = models.TimeField(verbose_name='Кінець')
    notes = models.TextField(blank=True, verbose_name='Нотатки')
    is_cancelled = models.BooleanField(default=False, verbose_name='Скасована пара')

    class Meta:
        ordering = ['day', 'start_time']
        verbose_name = 'Пара'
        verbose_name_plural = 'Пари'

    def __str__(self):
        return f'{self.get_day_display()} — {self.subject} ({self.start_time:%H:%M})'
