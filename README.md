# Brahui Language & Culture Portal

A production-ready Django 5 web application for preserving and promoting the Brahui language, culture, and heritage.

## Quick Start (3 commands)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run migrations (uses SQLite by default — no DB setup needed)
python manage.py migrate

# 3. Create admin user & run
python manage.py createsuperuser
python manage.py runserver
```

Then open: **http://127.0.0.1:8000**
Admin panel: **http://127.0.0.1:8000/admin**

## Apps Included
- **dictionary** — Searchable Brahui dictionary with categories, WoD, alphabet guide, phrases
- **foods** — Traditional food recipes with ingredients and cultural significance
- **stories** — Folklore, short stories, and proverbs
- **culture** — Heritage articles and cultural content
- **gallery** — Photo gallery with lightbox
- **blog** — Articles and blog posts
- **accounts** — User registration, login, profile
- **contact** — Contact form and FAQ
- **pages** — About, Privacy, Terms pages

## Tech Stack
- Python 3.12+ / Django 5
- SQLite (dev) / PostgreSQL (prod)
- Bootstrap 5 + Custom CSS Design System
- django-crispy-forms, django-taggit
- i18n: English, Urdu, Brahui

## Switch to PostgreSQL
Edit `.env` and update `brahui_portal/settings/dev.py` DATABASES section:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'brahui_portal',
        'USER': 'postgres',
        'PASSWORD': 'yourpassword',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## Production
```bash
pip install gunicorn
DJANGO_SETTINGS_MODULE=brahui_portal.settings.prod gunicorn brahui_portal.wsgi
```
