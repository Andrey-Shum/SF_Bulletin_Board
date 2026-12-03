"""
Команда загрузки категорий объявлений.

Назначение:
    Загружает категории из файла appBoard/category_data.py
    в таблицу Category базы данных.

    - Создаёт категории, которых ещё нет в базе.
    - Обновляет название и описание существующих категорий.
    - Не создаёт дубликаты при повторном запуске.

Использование:
    python manage.py load_categories
"""

from django.core.management.base import BaseCommand
from appBoard.category_data import CATEGORIES
from appBoard.models import Category


class Command(BaseCommand):
    """Пользовательская команда Django для загрузки категорий."""

    # Краткое описание команды, отображаемое в справке Django.
    help = 'Загрузка категорий объявлений из category_data.py'

    def handle(self, *args, **options):
        """
        Основной метод выполнения команды.

        Перебирает категории из CATEGORIES и добавляет их в базу
        либо обновляет существующие записи.
        """

        # Счётчики созданных и обновлённых категорий.
        created_count = 0
        updated_count = 0

        # Перебираем все категории из файла category_data.py.
        for category_data in CATEGORIES:

            # Ищем категорию по уникальному slug.
            # Если категория не найдена — создаём её.
            # Если найдена — обновляем поля из defaults.
            category, created = Category.objects.update_or_create(
                slug=category_data['slug'],
                defaults={
                    'name': category_data['name'],
                    'description': category_data['description'],
                }
            )

            if created:
                created_count += 1
            else:
                updated_count += 1

        # Выводим итоговое сообщение в терминал.
        self.stdout.write(
            self.style.SUCCESS(
                f'Загрузка завершена. '
                f'Создано: {created_count}, обновлено: {updated_count}.'
            )
        )
