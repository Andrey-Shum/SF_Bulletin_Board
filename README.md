# SF_Bulletin_Board

=== Ru =========================================================================
Техническое задание

Нам необходимо разработать интернет-ресурс для фанатского сервера одной
известной MMORPG — что-то вроде доски объявлений.

Пользователи нашего ресурса должны иметь возможность
зарегистрироваться в нём по e-mail, получив письмо с кодом подтверждения
регистрации. После регистрации им становится доступно
создание и редактирование объявлений.

Объявления состоят из заголовка и текста, внутри которого могут быть картинки,
встроенные видео и другой контент.

Пользователи могут отправлять отклики на объявления других пользователей,
состоящие из простого текста. При отправке отклика пользователь должен получить
e-mail с оповещением о нём.
Также пользователю должна быть доступна
приватная страница с откликами на его объявления, внутри которой он может
фильтровать отклики по объявлениям, удалять их и принимать
(при принятии отклика пользователю, оставившему отклик,
также должно прийти уведомление). Кроме того, пользователь обязательно должен
определить объявление в одну из следующих категорий: Танки, Хилы, ДД, Торговцы,
Гилдмастеры, Квестгиверы, Кузнецы, Кожевники, Зельевары, Мастера заклинаний.

Также мы бы хотели иметь возможность отправлять пользователям новостные рассылки.

Заранее спасибо!

--------------------------------------------------------------------------------

# SF Bulletin Board

Веб-приложение доски объявлений для фанатского сервера MMORPG. Пользователи могут публиковать объявления, распределять их по категориям, оставлять отклики, управлять откликами на собственные объявления и подписываться на рассылки о новых публикациях.

## Основные возможности

### Пользователи и аккаунты
- Регистрация с использованием электронной почты.
- Подтверждение адреса электронной почты перед началом работы с сайтом.
- Вход в систему по email и паролю.
- Личный профиль пользователя.

### Объявления
- Создание и редактирование собственных объявлений.
- Просмотр списка объявлений и отдельных публикаций.
- Выбор категории для каждого объявления.
- Форматирование текста с помощью встроенного редактора CKEditor 5.
- Добавление изображений и видеоматериалов.
- Проверка загружаемых видео и ограничение типов и размера загружаемых изображений.
- Очистка HTML-содержимого перед отображением.

### Отклики
- Возможность оставлять отклики на объявления других пользователей.
- Уведомление автора объявления о новом отклике по электронной почте.
- Личная страница со списком откликов на объявления текущего пользователя.
- Фильтрация откликов по объявлению и статусу.
- Возможность принять или удалить отклик.
- Уведомление автора отклика о его принятии.

### Категории и подписки
Объявления распределяются по тематическим категориям:

- Танки
- Хилы
- ДД
- Торговцы
- Гилдмастеры
- Квестгиверы
- Кузнецы
- Кожевники
- Зельевары
- Мастера заклинаний

Пользователь может подписаться на интересующие категории и получать уведомления о новых объявлениях в них.

### Рассылки
- Отправка уведомлений подписчикам при появлении нового объявления в выбранной категории.
- Формирование еженедельной подборки новых объявлений по категориям, на которые подписан пользователь.
- Выполнение фоновых и периодических задач с помощью Celery и Redis.

### Интерфейс
- Адаптивное оформление на Bootstrap 5.3.8.
- Единый базовый шаблон страниц.
- Общая зелёная цветовая тема.
- Оформление главной страницы, объявлений, откликов, профиля, подписок и страниц регистрации и входа.
- Использование стандартной административной панели Django.

## Технологии

| Технология | Назначение |
|---|---|
| Python 3.13 | Основной язык программирования |
| Django 5.2.3 | Веб-фреймворк |
| SQLite | База данных |
| Django Allauth | Регистрация, вход и подтверждение email |
| CKEditor 5 | Редактирование содержимого объявлений |
| Celery | Выполнение фоновых задач |
| Redis | Брокер сообщений и хранение результатов Celery |
| Django Celery Beat | Планирование периодических задач |
| Bootstrap 5.3.8 | Оформление пользовательского интерфейса |
| Pillow | Работа с изображениями |
| python-decouple | Чтение настроек из переменных окружения |
| nh3 | Очистка HTML-содержимого |

## Структура проекта

Основные приложения Django:

- **BulletinBoard** — конфигурация проекта, настройки, маршруты и подключение Celery.
- **appAccounts** — пользовательские страницы, профиль и форма регистрации.
- **appBoard** — объявления, категории, отклики, формы, представления и административное управление.
- **appSubscriptions** — подписки на категории и задачи почтовых рассылок.

## Установка и запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/Andrey-Shum/SF_Bulletin_Board.git
cd SF_Bulletin_Board
```

### 2. Создание виртуального окружения

```bash
python3 -m venv .venv
```

Активация в Linux:

```bash
source .venv/bin/activate
```

### 3. Установка зависимостей

Файл `requirements.txt` находится в корне репозитория:

```bash
pip install -r requirements.txt
```

### 4. Настройка переменных окружения

В каталоге проекта `BulletinBoard` необходимо создать файл `.env`.

Пример содержимого:

```dotenv
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

EMAIL_HOST=smtp.example.com
EMAIL_PORT=465
EMAIL_HOST_USER=your-email@example.com
EMAIL_HOST_PASSWORD=your-email-password
EMAIL_USE_TLS=False
EMAIL_USE_SSL=True
DEFAULT_FROM_EMAIL=your-email@example.com
SERVER_EMAIL=your-email@example.com

CELERY_BROKER_URL=redis://127.0.0.1:6379/0
CELERY_RESULT_BACKEND=redis://127.0.0.1:6379/1
```

Укажите собственные значения параметров. Не размещайте реальные пароли, секретные ключи и другие конфиденциальные данные в публичном репозитории.

### 5. Запуск Redis

Для выполнения фоновых задач необходим запущенный Redis.

Убедитесь, что Redis установлен и доступен по адресу, указанному в `CELERY_BROKER_URL` и `CELERY_RESULT_BACKEND`.

### 6. Применение миграций

Перейдите в каталог с файлом `manage.py`:

```bash
cd BulletinBoard
```

Выполните миграции:

```bash
python manage.py migrate
```

### 7. Загрузка категорий

Для первоначального заполнения базы данных категориями объявлений выполните:

```bash
python manage.py load_categories
```

### 8. Создание администратора

```bash
python manage.py createsuperuser
```

### 9. Запуск Django

```bash
python manage.py runserver
```

После запуска сайт будет доступен по адресу:

```text
http://127.0.0.1:8000/
```

Административная панель Django:

```text
http://127.0.0.1:8000/admin/
```

## Запуск фоновых задач Celery

Для обработки фоновых задач необходимо отдельно запустить Celery Worker:

```bash
celery -A BulletinBoard worker -l info
```

Для выполнения периодических задач запустите Celery Beat:

```bash
celery -A BulletinBoard beat -l info
```

Redis, Django, Celery Worker и Celery Beat должны быть запущены для полноценной работы фоновых и периодических рассылок.

## Почтовые уведомления

В настройках проекта предусмотрен вывод отправляемых писем в консоль при разработке. Для реальной отправки писем необходимо настроить SMTP-сервер и использовать соответствующий почтовый backend Django.

Почтовые настройки задаются через переменные окружения в файле `.env`.

## Проверка проекта

Для проверки конфигурации Django выполните:

```bash
python manage.py check
```

## Назначение проекта

Проект разработан как тематическая доска объявлений для сообщества игроков MMORPG. Он объединяет публикацию объявлений, взаимодействие пользователей через отклики, подписки на категории и автоматические почтовые уведомления.

=== En =========================================================================
Specification

We need to develop an Internet resource for a fan server of one
famous MMORPG - something like a bulletin board.

Users of our resource should be able to
register in it by e-mail, receiving a letter with a confirmation code
registration. After registration, they will have access to
creating and editing advertisements.

Ads consist of a title and text, which may contain pictures,
embedded videos and other content.

Users can post responses to other users' advertisements,
consisting of plain text. When sending a response, the user should receive
e-mail with a notification about it.
The user must also have access to
a private page with responses to his advertisements, inside which he can
filter responses to ads, delete them and accept them
(when the response is accepted by the user who left the response,
a notification should also be sent). In addition, the user must
define the ad in one of the following categories: Tanks, Healers, Damage dealers,
Merchants, Guildmasters, Questgivers, Blacksmiths, Leatherworkers,
Potions Masters, Spellmasters.

We would also like to be able to send newsletters to users.

Thank you in advance!

--------------------------------------------------------------------------------

# SF Bulletin Board

A web-based bulletin board application for an MMORPG fan server. Users can publish advertisements, organize them into categories, post responses, manage responses to their own advertisements, and subscribe to notifications about new posts.

## Main Features

### Users and Accounts

- Registration using an email address.
- Email address verification before users can start using the website.
- Login using an email address and password.
- Personal user profile.

### Advertisements

- Create and edit your own advertisements.
- Browse the list of advertisements and view individual posts.
- Select a category for each advertisement.
- Format text using the built-in CKEditor 5 editor.
- Add images and video content.
- Validate uploaded videos and restrict the allowed image types and file sizes.
- Sanitize HTML content before displaying it.

### Responses

- Post responses to advertisements published by other users.
- Notify the advertisement author about new responses by email.
- A personal page listing responses to the current user's advertisements.
- Filter responses by advertisement and status.
- Accept or delete responses.
- Notify the response author when their response is accepted.

### Categories and Subscriptions

Advertisements are organized into the following thematic categories:

- Tanks
- Healers
- DPS
- Merchants
- Guild Masters
- Quest Givers
- Blacksmiths
- Leatherworkers
- Alchemists
- Enchanters

Users can subscribe to the categories they are interested in and receive notifications about new advertisements published in those categories.

### Email Notifications

- Send notifications to subscribers when a new advertisement is published in a selected category.
- Generate a weekly digest of new advertisements from the categories a user has subscribed to.
- Run background and scheduled tasks using Celery and Redis.

### User Interface

- Responsive interface built with Bootstrap 5.3.8.
- Shared base template for website pages.
- Consistent green color theme.
- Styled home page, advertisements, responses, profile, subscriptions, registration, and login pages.
- Uses the standard Django administration interface.

## Technologies

| Technology | Purpose |
|---|---|
| Python 3.13 | Main programming language |
| Django 5.2.3 | Web framework |
| SQLite | Database |
| Django Allauth | Registration, login, and email verification |
| CKEditor 5 | Advertisement content editing |
| Celery | Background task processing |
| Redis | Celery message broker and result backend |
| Django Celery Beat | Periodic task scheduling |
| Bootstrap 5.3.8 | User interface styling |
| Pillow | Image processing |
| python-decouple | Reading settings from environment variables |
| nh3 | HTML content sanitization |

## Project Structure

The main Django applications are:

- **BulletinBoard** — project configuration, settings, URL routing, and Celery integration.
- **appAccounts** — user pages, profiles, and registration form.
- **appBoard** — advertisements, categories, responses, forms, views, and administrative management.
- **appSubscriptions** — category subscriptions and email notification tasks.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Andrey-Shum/SF_Bulletin_Board.git
cd SF_Bulletin_Board
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate it on Linux:

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

The `requirements.txt` file is located in the repository root:

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the `BulletinBoard` project directory.

Example contents:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

EMAIL_HOST=smtp.example.com
EMAIL_PORT=465
EMAIL_HOST_USER=your-email@example.com
EMAIL_HOST_PASSWORD=your-email-password
EMAIL_USE_TLS=False
EMAIL_USE_SSL=True
DEFAULT_FROM_EMAIL=your-email@example.com
SERVER_EMAIL=your-email@example.com

CELERY_BROKER_URL=redis://127.0.0.1:6379/0
CELERY_RESULT_BACKEND=redis://127.0.0.1:6379/1
```

Replace the example values with your own settings. Do not store real passwords, secret keys, or other sensitive information in a public repository.

### 5. Start Redis

Redis must be running to process background tasks.

Make sure Redis is installed and accessible at the addresses specified in `CELERY_BROKER_URL` and `CELERY_RESULT_BACKEND`.

### 6. Apply Database Migrations

Navigate to the directory containing `manage.py`:

```bash
cd BulletinBoard
```

Run the migrations:

```bash
python manage.py migrate
```

### 7. Load Categories

To populate the database with the initial advertisement categories, run:

```bash
python manage.py load_categories
```

### 8. Create an Administrator Account

```bash
python manage.py createsuperuser
```

### 9. Run Django

```bash
python manage.py runserver
```

After the server starts, the website will be available at:

```text
http://127.0.0.1:8000/
```

The Django administration panel is available at:

```text
http://127.0.0.1:8000/admin/
```

## Running Celery Background Tasks

Celery Worker must be started separately to process background tasks:

```bash
celery -A BulletinBoard worker -l info
```

To run scheduled tasks, start Celery Beat:

```bash
celery -A BulletinBoard beat -l info
```

Redis, Django, Celery Worker, and Celery Beat must all be running for background processing and scheduled email notifications to work properly.

## Email Notifications

During development, the project is configured to output sent emails to the console. To send real emails, configure an SMTP server and use the appropriate Django email backend.

Email settings are provided through environment variables in the `.env` file.

## Project Checks

To check the Django project configuration, run:

```bash
python manage.py check
```

## Project Purpose

This project was developed as a thematic bulletin board for an MMORPG gaming community. It brings together advertisement publishing, user interaction through responses, category subscriptions, and automated email notifications.
