[English](README.md) | Русский

<h1 align="center">Django News Portal</h1>

<p align="center">
  Полнофункциональная новостная платформа на Django и PostgreSQL с серверным рендерингом страниц, авторизацией пользователей,
  комментариями, REST API и Docker-окружением для развёртывания с Gunicorn и Nginx.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Django-5.0-092E20?logo=django&logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white" alt="Docker">
  <a href="https://github.com/nikolaitolmachev/django-news/actions/workflows/django.yml">
    <img src="https://github.com/nikolaitolmachev/django-news/actions/workflows/django.yml/badge.svg?branch=main" alt="Django CI">
  </a>
  <img src="https://img.shields.io/badge/License-MIT-yellow" alt="License">
</p>

<p align="center">
  <img src="assets/demo.gif" alt="Демонстрация Django News Portal" width="820">
</p>

<p align="center">
  <sub>
    Демонстрация: просмотр новостей, фильтрация по категориям, открытие статьи, добавление комментария, переключение темы и работа с REST API.
  </sub>
</p>

## Возможности

- 📰 Создание, редактирование и публикация новостей сотрудниками, включая загрузку изображений
- 🗂️ Просмотр и фильтрация по категориям и тегам
- 💬 Комментарии для авторизованных пользователей
- 👤 Регистрация, вход, управление профилем, смена и восстановление пароля
- 🔐 Вход по имени пользователя или электронной почте
- 📡 REST API на Django REST Framework и Djoser
- 🔑 Аутентификация по токену и сессии
- 🔎 Фильтрация, поиск, сортировка и пагинация
- 🛡️ Разграничение прав доступа для сотрудников и пользователей с доступом только на чтение
- 🖥️ Настроенный интерфейс администрирования Django
- 📱 Адаптивный интерфейс на Bootstrap
- 🌗 Светлая и тёмная темы на стороне клиента

---

## Используемые технологии

| Область | Технологии |
| --- | --- |
| Backend | Python 3.12, Django 5.0 |
| API | Django REST Framework 3.15, Djoser |
| База данных | PostgreSQL 16 |
| Frontend | Bootstrap 5.3, HTML5, CSS3 |
| Веб-сервер | Gunicorn, Nginx |
| Контейнеризация | Docker, Docker Compose |
| Тестирование | Django TestCase, DRF APIClient |
| Дополнительные библиотеки | django-filter, Pillow, psycopg2-binary, python-dotenv |

---

## Архитектура

```text
Браузер / API-клиент
         │
         ▼
       Nginx
         │
         ▼
 Gunicorn + Django
         │
    ┌────┴────┐
    ▼         ▼
PostgreSQL  Static / Media
```

---

## Структура проекта

```text
django-news/
├── .github/workflows/         # CI-процесс GitHub Actions
├── assets/                    # GIF-демонстрация и скриншоты для README
├── config/                    # Настройки Django, URL-маршруты, WSGI и ASGI
├── news/                      # Новости, категории, теги, комментарии и REST API
│   ├── api/                   # ViewSet, сериализаторы и права доступа
│   ├── migrations/            # Миграции базы данных
│   ├── static/                # Статические файлы приложения
│   ├── templates/news/        # Шаблоны новостей
│   ├── templatetags/          # Пользовательские теги шаблонов
│   └── tests/                 # Тесты моделей, представлений и API
├── users/                     # Аутентификация и профили пользователей
│   ├── management/            # Пользовательские команды Django
│   ├── templates/users/       # Шаблоны аутентификации и профиля
│   └── tests/                 # Тесты форм, аутентификации и представлений
├── nginx/
│   └── default.conf           # Конфигурация Nginx
├── static/                    # Статические файлы проекта
├── templates/                 # Общие шаблоны, кастомная админка и страницы ошибок
├── .dockerignore              # Исключения для Docker-сборки
├── .env.example               # Шаблон переменных окружения
├── .gitignore                 # Исключения Git
├── docker-compose.yml         # Конфигурация контейнеров приложения
├── Dockerfile                 # Образ Django-приложения
├── entrypoint.sh              # Скрипт запуска контейнера
├── LICENSE
├── manage.py                  # Точка входа для управления Django
├── README.md
├── README.ru.md
└── requirements.txt           # Python-зависимости
```

Пользовательские медиафайлы и собранные статические файлы исключены из системы контроля версий.

---

## Права доступа

| Действие | Неавторизованный пользователь | Авторизованный пользователь | Сотрудник |
|---|---|---|---|
| Просмотр опубликованных статей | ✓ | ✓ | ✓ |
| Добавление комментариев | — | ✓ | ✓ |
| Управление новостями (создание, редактирование, удаление) | — | — | ✓ |

---

## Скриншоты

<table align="center">
  <tr>
    <td align="center">
      <img src="assets/screens/home.jpg" alt="Лента новостей">
    </td>
    <td align="center">
      <img src="assets/screens/article.jpg" alt="Страница статьи">
    </td>
    <td align="center">
      <img src="assets/screens/dark-theme.jpg" alt="Тёмная тема">
    </td>
  </tr>
  <tr>
    <td align="center"><b>Лента новостей</b></td>
    <td align="center"><b>Страница статьи</b></td>
    <td align="center"><b>Тёмная тема</b></td>
  </tr>
  <tr>
    <td align="center">
      <img src="assets/screens/profile.jpg" alt="Профиль пользователя">
    </td>
    <td align="center">
      <img src="assets/screens/admin.jpg" alt="Админ-панель Django">
    </td>
    <td align="center">
      <img src="assets/screens/api.jpg" alt="Просмотр REST API">
    </td>
  </tr>
  <tr>
    <td align="center"><b>Профиль пользователя</b></td>
    <td align="center"><b>Админ-панель Django</b></td>
    <td align="center"><b>REST API</b></td>
  </tr>
</table>

---

## REST API

| Метод | Endpoint | Доступ |
| --- | --- | --- |
| `GET` | `/api/news/` | Для всех |
| `POST` | `/api/news/` | Только для сотрудников |
| `GET` | `/api/news/{id}/` | Для всех |
| `PUT` / `PATCH` | `/api/news/{id}/` | Только для сотрудников |
| `DELETE` | `/api/news/{id}/` | Только для сотрудников |
| `GET` | `/api/news/{id}/category/` | Для всех |

Аутентификация по токену реализована с помощью Djoser:

```text
POST /auth/token/login/
POST /auth/token/logout/
```

Пример авторизованного запроса:

```bash
curl \
  -H "Authorization: Token YOUR_TOKEN" \
  "http://localhost:8000/api/news/?category=1&search=django&ordering=-time_created"
```

API поддерживает фильтрацию по категориям и статусу публикации, текстовый поиск, сортировку и пагинацию с параметрами limit и offset.

---

## Установка и запуск

### Клонируйте репозиторий

```bash
git clone https://github.com/nikolaitolmachev/django-news.git
cd django-news
```

### Быстрый запуск с Docker

#### 1. Создайте файл с переменными окружения

```bash
cp .env.example .env
```

Полный список доступных переменных окружения указан в `.env.example`.

Как минимум задайте безопасные значения для следующих переменных:

```env
SECRET_KEY=replace-with-a-long-random-secret-key
DB_PASSWORD=replace-with-your-database-password

DJANGO_SUPERUSER_USERNAME=admin
DJANGO_SUPERUSER_EMAIL=admin@example.com
DJANGO_SUPERUSER_PASSWORD=replace-with-a-secure-password
```

#### 2. Соберите и запустите контейнеры

```bash
docker compose up -d --build
```

Приложение будет доступно по адресу:

```text
http://localhost:8000
```

Админ-панель Django:

```text
http://localhost:8000/admin/
```

#### 3. Просмотр логов контейнеров

```bash
docker compose logs -f
```

#### 4. Остановка проекта

```bash
docker compose down
```

### Локальная разработка

Для локального запуска требуется работающий PostgreSQL, а также заранее созданные база данных и пользователь, параметры которых соответствуют значениям в `.env`.

#### 1. Создайте и активируйте виртуальное окружение

```bash
python -m venv .venv
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

#### 2. Установите зависимости

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

#### 3. Настройте переменные окружения

```bash
cp .env.example .env
```

Для локально установленного PostgreSQL укажите:

```env
SECRET_KEY=replace-with-a-long-random-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

DB_NAME=djangonews_db
DB_USER=djangonews
DB_PASSWORD=replace-with-your-database-password
DB_HOST=127.0.0.1
DB_PORT=5432
```

#### 4. Примените миграции

```bash
python manage.py migrate
```

#### 5. Создайте администратора

```bash
python manage.py createsuperuser
```

#### 6. Запустите сервер разработки

```bash
python manage.py runserver
```

Сервер разработки будет доступен по адресу:

```text
http://127.0.0.1:8000
```

---

## Тестирование

### Локально

```bash
python manage.py test
```

### В Docker

```bash
docker compose exec web python manage.py test
```

Сейчас тестовый набор включает **61 тест**, которые проверяют:

- работу моделей и связи между ними
- генерацию slug
- пользовательские менеджеры
- серверные представления
- категории и теги
- комментарии
- формы и валидацию
- аутентификацию по имени пользователя и электронной почте
- регистрацию пользователей и управление профилем
- смену пароля
- CRUD-операции REST API
- фильтрацию и поиск
- разграничение прав доступа по ролям

---

## Лицензия

Проект распространяется по лицензии MIT. Подробнее — в файле [LICENSE](LICENSE).
