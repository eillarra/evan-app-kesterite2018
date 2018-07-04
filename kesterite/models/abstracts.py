import os
import uuid

from django.core.validators import FileExtensionValidator
from django.db import models
from django.template.defaultfilters import slugify
from django_countries.fields import CountryField


class Abstract(models.Model):
    """
    Page/poster abstract.
    """
    FOLDER = 'private/abstracts'
    TYPE_CHOICES = (
        ('oral', 'Oral'),
        ('poster', 'Poster'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=160)
    email = models.EmailField()
    affiliation = models.CharField(max_length=160)
    country = CountryField()
    content = models.TextField()
    file = models.FileField(upload_to=FOLDER, validators=[FileExtensionValidator(['pdf'])])
    preferred_type = models.CharField(max_length=8, choices=TYPE_CHOICES, default='poster')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def delete(self, *args, **kwargs):
        if os.path.isfile(self.file.path):
            os.remove(self.file.path)
        super().delete(*args, **kwargs)

    def __str__(self) -> str:
        return self.name

    @property
    def slug(self) -> str:
        return slugify(self.name)
