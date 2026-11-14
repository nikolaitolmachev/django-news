English | [Русский](README.ru.md)

<h1 align="center">Django News Portal</h1>

<p align="center">
  A full-featured news platform built with Django and PostgreSQL, featuring server-rendered pages, user authentication,
  comments, a REST API, and a production-oriented Docker stack with Gunicorn and Nginx.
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
  <img src="assets/demo.gif" alt="Django News Portal demo" width="820">
</p>

<p align="center">
  <sub>
    Demo: browsing news, filtering by category, viewing an article, posting a comment, switching themes, and exploring the REST API.
  </sub>
</p>

## Features

* 📰 Staff-managed creation, editing, and publication of news articles with image uploads
* 🗂️ Browsing and filtering by categories and tags
* 💬 Comments for authenticated users
* 👤 Registration, login, profile management, password change, and password reset
* 🔐 Authentication with username or email
* 📡 REST API powered by Django REST Framework and Djoser
* 🔑 Token and session authentication
* 🔎 Filtering, search, ordering, and pagination
* 🛡️ Role-based permissions for staff members and read-only users
* 🖥️ Customized Django administration interface
* 📱 Responsive Bootstrap-based interface
* 🌗 Client-side light and dark themes

---

## Tech Stack

| Area                | Technologies                                          |
| ------------------- | ----------------------------------------------------- |
| Backend             | Python 3.12, Django 5.0                               |
| API                 | Django REST Framework 3.15, Djoser                    |
| Database            | PostgreSQL 16                                         |
| Frontend            | Bootstrap 5.3, HTML5, CSS3                            |
| Web server          | Gunicorn, Nginx                                       |
| Containerization    | Docker, Docker Compose                                |
| Testing             | Django TestCase, DRF APIClient                        |
| Additional packages | django-filter, Pillow, psycopg2-binary, python-dotenv |

---

## Architecture

```text
Browser / API Client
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

## Project Structure

```text
django-news/
├── .github/workflows/         # GitHub Actions CI workflow
├── assets/                    # README demo GIF and screenshots
├── config/                    # Django settings, URLs, WSGI and ASGI
├── news/                      # News, categories, tags, comments and REST API
│   ├── api/                   # ViewSet, serializers and permissions
│   ├── migrations/            # Database migrations
│   ├── static/                # Application-level static files
│   ├── templates/news/        # News templates
│   ├── templatetags/          # Custom template tags
│   └── tests/                 # Model, view and API tests
├── users/                     # Authentication and user profiles
│   ├── management/            # Custom management commands
│   ├── templates/users/       # Authentication and profile templates
│   └── tests/                 # Form, authentication and view tests
├── nginx/
│   └── default.conf           # Nginx configuration
├── static/                    # Project-level static files
├── templates/                 # Shared templates, custom admin and error pages
├── .dockerignore              # Docker build exclusions
├── .env.example               # Environment variable template
├── .gitignore                 # Git exclusions
├── docker-compose.yml         # Multi-container application stack
├── Dockerfile                 # Django application image
├── entrypoint.sh              # Container startup script
├── LICENSE
├── manage.py                  # Django management entry point
├── README.md
├── README.ru.md
└── requirements.txt           # Python dependencies
```

User-uploaded media files and collected static files are excluded from version control.

---

## Permissions

| Action | Anonymous | Authenticated | Staff |
|---|---|---|---|
| View published articles | ✓ | ✓ | ✓ |
| Add comments | — | ✓ | ✓ |
| Manage news (create, edit, delete) | — | — | ✓ |

---

## Screenshots

<table align="center">
  <tr>
    <td align="center">
      <img src="assets/screens/home.jpg" alt="News feed">
    </td>
    <td align="center">
      <img src="assets/screens/article.jpg" alt="Article page">
    </td>
    <td align="center">
      <img src="assets/screens/dark-theme.jpg" alt="Dark theme">
    </td>
  </tr>
  <tr>
    <td align="center"><b>News Feed</b></td>
    <td align="center"><b>Article Page</b></td>
    <td align="center"><b>Dark Theme</b></td>
  </tr>
  <tr>
    <td align="center">
      <img src="assets/screens/profile.jpg" alt="User profile">
    </td>
    <td align="center">
      <img src="assets/screens/admin.jpg" alt="Django administration">
    </td>
    <td align="center">
      <img src="assets/screens/api.jpg" alt="Browsable REST API">
    </td>
  </tr>
  <tr>
    <td align="center"><b>User Profile</b></td>
    <td align="center"><b>Django Admin</b></td>
    <td align="center"><b>Browsable API</b></td>
  </tr>
</table>

---

## REST API

| Method          | Endpoint                   | Access         |
| --------------- | -------------------------- |----------------|
| `GET`           | `/api/news/`               | Public         |
| `POST`          | `/api/news/`               | Staff only     |
| `GET`           | `/api/news/{id}/`          | Public         |
| `PUT` / `PATCH` | `/api/news/{id}/`          | Staff only     |
| `DELETE`        | `/api/news/{id}/`          | Staff only     |
| `GET`           | `/api/news/{id}/category/` | Public         |

Token authentication is provided by Djoser:

```text
POST /auth/token/login/
POST /auth/token/logout/
```

Example authenticated request:

```bash
curl \
  -H "Authorization: Token YOUR_TOKEN" \
  "http://localhost:8000/api/news/?category=1&search=django&ordering=-time_created"
```

The API supports category and publication-status filtering, text search, ordering, and limit-offset pagination.

---

## Getting Started

### Clone the Repository

```bash
git clone https://github.com/nikolaitolmachev/django-news.git
cd django-news
```

### Quick Start with Docker

#### 1. Create the environment file

```bash
cp .env.example .env
```
See `.env.example` for the complete list of available environment variables.

Set secure values for at least:

```env
SECRET_KEY=replace-with-a-long-random-secret-key
DB_PASSWORD=replace-with-your-database-password

DJANGO_SUPERUSER_USERNAME=admin
DJANGO_SUPERUSER_EMAIL=admin@example.com
DJANGO_SUPERUSER_PASSWORD=replace-with-a-secure-password
```

#### 2. Build and start the containers

```bash
docker compose up -d --build
```

The application will be available at:

```text
http://localhost:8000
```

Django administration:

```text
http://localhost:8000/admin/
```

#### 3. View container logs

```bash
docker compose logs -f
```

#### 4. Stop the project

```bash
docker compose down
```

### Local Development

Local development requires a running PostgreSQL instance and an existing database and user matching the values in `.env`.

#### 1. Create and activate a virtual environment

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

#### 2. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

#### 3. Configure environment variables

```bash
cp .env.example .env
```

For a locally installed PostgreSQL server, configure:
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

#### 4. Apply migrations

```bash
python manage.py migrate
```

#### 5. Create an administrator

```bash
python manage.py createsuperuser
```

#### 6. Start the development server

```bash
python manage.py runserver
```

The development server will be available at:
```text
http://127.0.0.1:8000
```

---

## Running Tests

### Locally

```bash
python manage.py test
```

### Inside Docker

```bash
docker compose exec web python manage.py test
```

The test suite currently contains **61 tests** covering:

* model behavior and relationships
* slug generation
* custom managers
* server-rendered views
* categories and tags
* comments
* forms and validation
* username and email authentication
* user registration and profile management
* password changes
* REST API CRUD operations
* filtering and search
* role-based permissions

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.