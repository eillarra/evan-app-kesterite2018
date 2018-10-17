from django.core.mail import EmailMultiAlternatives
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.template.loader import render_to_string
from django_countries.fields import CountryField


class PhdDayRegistration(models.Model):
    """
    PhD day registration. Free.
    """
    name = models.CharField(max_length=160)
    email = models.EmailField(unique=True)
    affiliation = models.CharField(max_length=160)
    country = CountryField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'PhD day registration'

    def __str__(self) -> str:
        return self.name


@receiver(post_save, sender=PhdDayRegistration)
def phd_day_registration_post_save(sender, instance, created, *args, **kwargs):
    if created:
        subject = '[Kesterite 2018] Your registration for the PhD day'
        from_email, to = 'phd-day@kesterite.eu', [f'{instance.name} <{instance.email}>']
        text_content = render_to_string('emails/phd_day_registration.txt', {'registration': instance})

        msg = EmailMultiAlternatives(subject, text_content, from_email, to)
        msg.send()
