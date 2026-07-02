from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Subject',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=120, verbose_name='Назва предмета')),
            ],
            options={'verbose_name': 'Предмет', 'verbose_name_plural': 'Предмети', 'ordering': ['title']},
        ),
        migrations.CreateModel(
            name='Teacher',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('full_name', models.CharField(max_length=120, verbose_name='ПІБ викладача')),
            ],
            options={'verbose_name': 'Викладач', 'verbose_name_plural': 'Викладачі', 'ordering': ['full_name']},
        ),
        migrations.CreateModel(
            name='Lesson',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('day', models.CharField(choices=[('monday', 'Понеділок'), ('tuesday', 'Вівторок'), ('wednesday', 'Середа'), ('thursday', 'Четвер'), ('friday', "П'ятниця"), ('saturday', 'Субота'), ('sunday', 'Неділя')], max_length=20, verbose_name='День тижня')),
                ('classroom', models.CharField(max_length=30, verbose_name='Аудиторія')),
                ('start_time', models.TimeField(verbose_name='Початок')),
                ('end_time', models.TimeField(verbose_name='Кінець')),
                ('notes', models.TextField(blank=True, verbose_name='Нотатки')),
                ('is_cancelled', models.BooleanField(default=False, verbose_name='Скасована пара')),
                ('subject', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='lessons', to='schedule.subject', verbose_name='Предмет')),
                ('teacher', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='lessons', to='schedule.teacher', verbose_name='Викладач')),
            ],
            options={'verbose_name': 'Пара', 'verbose_name_plural': 'Пари', 'ordering': ['day', 'start_time']},
        ),
    ]
