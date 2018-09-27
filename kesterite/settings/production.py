import os

from urllib.parse import urlparse

from .base import *  # noqa


DEBUG = False

APP_DOMAIN = 'kesterite.eu'
ALLOWED_HOSTS = ('www.{0}'.format(APP_DOMAIN),)
MEDIA_ROOT = '/storage/sites/kesterite/'

SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SESSION_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SECURE = not DEBUG
CSRF_USE_SESSIONS = not DEBUG


# https://docs.djangoproject.com/en/2.1/ref/settings/#databases

db = urlparse(os.environ.get('DATABASE_URL'))
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': db.path[1:],
        'USER': db.username,
        'PASSWORD': db.password,
        'HOST': db.hostname,
        'PORT': db.port,
    }
}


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


# https://docs.djangoproject.com/en/2.1/howto/static-files/deployment/
# https://django-compressor.readthedocs.io/en/latest/

AWS_ACCESS_KEY_ID = os.environ.get('MINIO_ACCESS_KEY')
AWS_SECRET_ACCESS_KEY = os.environ.get('MINIO_SECRET_KEY')
AWS_DEFAULT_ACL = 'public-read'
AWS_QUERYSTRING_AUTH = False
AWS_IS_GZIPPED = True

AWS_S3_ENDPOINT_URL = 'https://tw06v070.ugent.be'
AWS_STORAGE_BUCKET_NAME = 'kesterite'
AWS_S3_OBJECT_PARAMETERS = {
    'CacheControl': 'max-age=31536000',
}

COMPRESS_URL = f'{AWS_S3_ENDPOINT_URL}/{AWS_STORAGE_BUCKET_NAME}/statics/'
COMPRESS_STORAGE = 'kesterite.storages.StaticsS3Boto3Storage'

STATIC_URL = COMPRESS_URL
STATICFILES_STORAGE = 'kesterite.storages.CachedS3Boto3Storage'

MEDIA_URL = f'{AWS_S3_ENDPOINT_URL}/{AWS_STORAGE_BUCKET_NAME}/media/'
DEFAULT_FILE_STORAGE = 'kesterite.storages.MediaS3Boto3Storage'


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
