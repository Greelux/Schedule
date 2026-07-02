from django.urls import path
from . import views

app_name = 'schedule'

urlpatterns = [
    path('', views.home, name='home'),
    path('schedule/', views.week_schedule, name='week_schedule'),
    path('schedule/<str:day>/', views.day_schedule, name='day_schedule'),
    path('lesson/<int:pk>/', views.lesson_detail, name='lesson_detail'),
    path('teachers/', views.teachers, name='teachers'),
]
