from .base import *  # noqa


DEBUG = True

ALLOWED_HOSTS = ('localhost',)
INTERNAL_IPS = ('127.0.0.1',)


# https://django-debug-toolbar.readthedocs.io/en/stable/

try:
    import debug_toolbar  # noqa
    INSTALLED_APPS += ('debug_toolbar',)  # noqa
    MIDDLEWARE += ('debug_toolbar.middleware.DebugToolbarMiddleware',)  # noqa
except Exception as e:
    pass


# https://docs.djangoproject.com/en/2.1/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'kesterite_dev',
        'USER': 'root',
        'PASSWORD': '',
        'HOST': '127.0.0.1',
        'PORT': 3306,
    }
}


# https://docs.djangoproject.com/en/2.1/topics/cache/

CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.dummy.DummyCache',
    }
}


# https://docs.djangoproject.com/en/2.1/topics/email/

EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
