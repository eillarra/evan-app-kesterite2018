from django.db import models
from django.template.defaultfilters import slugify
from django_countries.fields import CountryField


class Abstract(models.Model):
    """
    Pape/poster abstract.
    """
    FOLDER = 'abstracts'

    name = models.CharField(max_length=160)
    affiliation = models.CharField(max_length=160)
    country = CountryField()
    content = models.TextField(null=True, blank=True)
    file = models.FileField(upload_to=FOLDER)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self) -> str:
        return self.name

    @property
    def slug(self) -> str:
        return slugify(self.name)
