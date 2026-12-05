import os

from celery import Celery


# Указываем Django настройки, используемые приложением Celery.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'BulletinBoard.settings')

app = Celery('BulletinBoard')

# Загружаем настройки Celery из Django settings.py.
# Все параметры с префиксом CELERY_ будут автоматически доступны Celery.
app.config_from_object('django.conf:settings', namespace='CELERY')

# Автоматически обнаруживаем задачи во всех установленных Django-приложениях.
app.autodiscover_tasks()
