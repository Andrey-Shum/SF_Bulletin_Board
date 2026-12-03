from django.contrib import admin

from .models import Category, Advertisement, Response
from django.urls import path
from django.shortcuts import redirect
from django.contrib import messages
from django.core.management import call_command


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    change_list_template = 'admin/appBoard/category/change_list.html'
    # Поля, отображаемые в таблице категорий.
    list_display = ('name', 'slug', 'created_at')
    # Поля, по которым можно выполнять поиск.
    search_fields = ('name', 'slug')
    # Автоматическое заполнение slug на основе названия категории.
    prepopulated_fields = {'slug': ('name',)}

    def get_urls(self):
        """
        Собственный URL для запуска обновления категорий.
        Стандартные административные URL сохраняются.
        """
        urls = super().get_urls()
        # Создаём дополнительный URL для нашей кнопки.
        custom_urls = [
            path(
                'load-categories/',
                # Проверяем права администратора перед выполнением действия.
                self.admin_site.admin_view(self.load_categories),
                name='appBoard_category_load_categories',
            ),
        ]

        # Добавляем собственный URL к стандартным URL Django Admin.
        return custom_urls + urls

    def load_categories(self, request):
        """
        Обрабатывает нажатие кнопки обновления категорий.
        Запускает management command load_categories,
        которая синхронизирует данные из category_data.py с базой данных.
        """
        try:
            call_command('load_categories')

            messages.success(
                request,
                'Категории успешно обновлены из файла.'
            )

        except Exception as error:
            messages.error(
                request,
                f'Ошибка обновления категорий: {error}'
            )

        # Возвращаем администратора обратно к списку категорий.
        return redirect('..')



@admin.register(Advertisement)
class AdvertisementAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('title', 'content', 'author__username', 'author__email')
    date_hierarchy = 'created_at'


@admin.register(Response)
class ResponseAdmin(admin.ModelAdmin):
    list_display = ('id', 'advertisement', 'author', 'is_accepted', 'created_at')
    list_filter = ('is_accepted', 'created_at')
    search_fields = ('content', 'author__username', 'author__email')
    date_hierarchy = 'created_at'
