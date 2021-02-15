import os

from .base import *  # noqa


DEBUG = False

ALLOWED_HOSTS = (os.environ.get("DJANGO_ALLOWED_HOST", "www.kesterite.eu"),)
MEDIA_ROOT = "/storage/media/"

SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_HSTS_SECONDS = 31536000
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
CSRF_USE_SESSIONS = True


# https://docs.djangoproject.com/en/2.1/topics/cache/

CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': os.environ.get('REDIS_URL'),
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
            'IGNORE_EXCEPTIONS': True,
        }
    },
    'staticfiles': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        'LOCATION': 'django-staticfiles',
    },
}

CACHE_MIDDLEWARE_SECONDS = 30
USE_ETAGS = True


# https://docs.djangoproject.com/en/dev/topics/email/

DEFAULT_FROM_EMAIL = "Kesterite <kesterite@ugent.be>"
SERVER_EMAIL = "no-reply@ugent.be"
EMAIL_SUBJECT_PREFIX = "[Kesterite] "

EMAIL_HOST = "smtprelay.ugent.be"
EMAIL_PORT = 25


# https://github.com/johnsensible/django-sendfile

SENDFILE_ROOT = f'{MEDIA_ROOT}private'
SENDFILE_URL = '/-internal'


# https://docs.djangoproject.com/en/2.1/topics/logging/#django-security

LOGGING = {
    "version": 1,
    "disable_existing_loggers": True,
}
