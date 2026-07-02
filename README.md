# Homework 9 — Django “Розклад занять”

## Запуск

```bash
python -m venv .venv

.venv\Scripts\activate

pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata sample_data
python manage.py createsuperuser
python manage.py runserver
```

Потім відкрити:

- http://127.0.0.1:8000/ - головна
- http://127.0.0.1:8000/schedule/ - розклад на тиждень
- http://127.0.0.1:8000/schedule/monday/ - розклад конкретного дня
- http://127.0.0.1:8000/lesson/1/ - деталі пари
- http://127.0.0.1:8000/teachers/ - викладачі
- http://127.0.0.1:8000/admin/ - адмінка

## Що реалізовано

- Дані зберігаються у SQLite через Django models.
– Є сторінки: головний, тиждень, день, деталі пари, викладачі.
- З відміненими парами використовується сірий колір та закреслювання.
- У шаблонах використовується `forloop.counter`.
– Для сторінки дня є перевірка коректності дня тижня.
- У master-шаблон доданий sidebar із сьогоднішнім розкладом та поточною парою.
