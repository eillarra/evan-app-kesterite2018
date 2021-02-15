from captcha.fields import ReCaptchaField
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit
from django import forms
from django.conf import settings

from kesterite.models import Abstract, PhdDayRegistration


class AbstractForm(forms.ModelForm):
    class Meta(object):
        model = Abstract
        fields = '__all__'
        labels = {
            'name': 'Your full name',
            'content': 'Abstract',
            'file': 'Abstract file (PDF)',
            'preferred_type': 'Please indicate below your preferred presentation type'
        }
        help_texts = {
            'file': 'Please use the Word template linked above to generate this document.',
            'preferred_type': 'Because oral presentation requests will probably exceed the number of slots available, '
                              'all authors should be prepared to present a poster if their abstract is not selected '
                              'for an oral presentation.'
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.add_input(Submit('submit', 'Submit abstract', css_class='btn btn-primary mt-3'))

        if not settings.DEBUG:
            self.fields["captcha"] = ReCaptchaField()


class PhdDayRegistrationForm(forms.ModelForm):
    class Meta(object):
        model = PhdDayRegistration
        fields = '__all__'
        labels = {
            'name': 'Your full name',
            'email': 'Email',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.add_input(Submit('submit', 'Register for the PhD day', css_class='btn btn-primary mt-3'))

        if not settings.DEBUG:
            self.fields["captcha"] = ReCaptchaField()
