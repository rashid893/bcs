"""
brahui_portal/settings/dev.py
Development settings — uses SQLite so the project runs without PostgreSQL.
"""
from .base import *

DEBUG = True
ALLOWED_HOSTS = ['*']

# SQLite for quick start — no PostgreSQL required
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Print emails to console
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# No collectstatic needed in dev
STATICFILES_STORAGE = 'django.contrib.staticfiles.storage.StaticFilesStorage'
