import os

from .base import *  # noqa


DEBUG = False

APP_DOMAIN = 'kesterite.eu'
ALLOWED_HOSTS = ('www.{0}'.format(APP_DOMAIN),)
MEDIA_ROOT = '/storage/sites/kesterite/media/'

SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SESSION_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SECURE = not DEBUG
CSRF_USE_SESSIONS = not DEBUG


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


# https://docs.djangoproject.com/en/2.1/topics/email/

EMAIL_BACKEND = 'anymail.backends.mailgun.EmailBackend'

DEFAULT_FROM_EMAIL = 'Kesterite <webmaster@{0}>'.format(APP_DOMAIN)
SERVER_EMAIL = 'root@{0}'.format(APP_DOMAIN)
EMAIL_SUBJECT_PREFIX = '[{0}] '.format(APP_DOMAIN)

ANYMAIL = {
    'MAILGUN_API_URL': os.environ.get('MAILGUN_API_URL', 'https://api.eu.mailgun.net/v3'),
    'MAILGUN_API_KEY': os.environ.get('MAILGUN_API_KEY', 'MAILGUN_API_KEY'),
    'MAILGUN_SEND_DEFAULTS': {
        'esp_extra': {
            'sender_domain': os.environ.get('MAILGUN_SENDER_DOMAIN', 'MAILGUN_SENDER_DOMAIN'),
            'o:tag': 'kesterite',
            'o:testmode': 'no',
        }
    }
}


# https://github.com/johnsensible/django-sendfile

SENDFILE_ROOT = f'{MEDIA_ROOT}private'
SENDFILE_URL = '/-internal'


# https://docs.djangoproject.com/en/2.1/topics/logging/#django-security

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'null': {
            'class': 'logging.NullHandler',
        },
    },
    'loggers': {
        'django.security.DisallowedHost': {
            'handlers': ['null'],
            'propagate': False,
        },
    }
}
