import pytz
import os

from django.utils import timezone


def abstracts(request):
    bru_tz = pytz.timezone('Europe/Brussels')
    return {
        'SUBMISSIONS_OPEN': timezone.now() < bru_tz.localize(timezone.datetime(2018, 9, 8))
    }


def git_rev(request):
    return {
        'GIT_REV': os.environ.get('GIT_REV', None)
    }
