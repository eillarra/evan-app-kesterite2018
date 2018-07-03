from django.contrib import admin
from django.contrib.contenttypes.admin import GenericTabularInline
from django.contrib.flatpages.models import FlatPage

from kesterite.models import Block, Image


class ImagesInline(GenericTabularInline):
    model = Image
    extra = 0


class BlockAdmin(admin.ModelAdmin):
    list_display = ('id', 'page', 'key')
    list_filter = ('page',)
    inlines = (ImagesInline,)


admin.site.unregister(FlatPage)
admin.site.register(Block, BlockAdmin)
