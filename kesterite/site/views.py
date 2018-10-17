import os

from django.conf import settings
from django.contrib.flatpages.models import FlatPage
from django.contrib.messages.views import SuccessMessageMixin
from django.core.exceptions import PermissionDenied
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import View
from django.views.generic.edit import CreateView
from mimetypes import guess_type

from kesterite.models import Abstract, PhdDayRegistration
from .forms import AbstractForm, PhdDayRegistrationForm


class FirewallView(View):
    """
    Serves `private` assets, checking staff permissions beforehand.
    """
    def get(self, request, *args, **kwargs):
        if not request.user.is_staff:
            raise PermissionDenied

        path, filename = kwargs.get('path'), kwargs.get('filename')
        response = HttpResponse()
        url = f'{settings.SENDFILE_URL}{path}{filename}'
        guessed_mimetype, guessed_encoding = guess_type(filename)

        response['X-Accel-Redirect'] = url.encode('utf-8')
        response['Content-Type'] = guessed_mimetype if guessed_mimetype else 'application/octet-stream'
        response['Content-length'] = os.path.getsize(f'{settings.SENDFILE_ROOT}{path}{filename}')
        if guessed_encoding:
            response['Content-Encoding'] = guessed_encoding

        return response


class AbstractCreate(SuccessMessageMixin, CreateView):
    model = Abstract
    template_name = 'flatpages/abstracts.html'
    form_class = AbstractForm
    success_url = reverse_lazy('abstracts')
    success_message = 'Thank you! We have received your abstract submission.'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['flatpage'] = FlatPage.objects.get(url='/abstracts/')
        return context


class PhdDayRegistrationCreate(SuccessMessageMixin, CreateView):
    model = PhdDayRegistration
    template_name = 'flatpages/phd_day_registrations.html'
    form_class = PhdDayRegistrationForm
    success_url = reverse_lazy('phd_day')
    success_message = 'Thank you! You are now registered for the Kesterite PhD day.'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['flatpage'] = FlatPage.objects.get(url='/phd-day/registration/')
        return context
