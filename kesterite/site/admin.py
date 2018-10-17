from django.contrib import admin
from django.contrib.contenttypes.admin import GenericTabularInline
from django.contrib.flatpages.models import FlatPage

from kesterite.models import Abstract, Block, Image, PhdDayRegistration


admin.site.unregister(FlatPage)


class ImagesInline(GenericTabularInline):
    model = Image
    extra = 0


@admin.register(Block)
class BlockAdmin(admin.ModelAdmin):
    list_display = ('id', 'page', 'key')
    list_filter = ('page',)
    inlines = (ImagesInline,)

    def get_readonly_fields(self, request, obj=None):
        if not request.user.is_superuser:
            return ('key', 'notes')
        return ()


@admin.register(Abstract)
class AbstractAdmin(admin.ModelAdmin):
    date_hierarchy = 'created_at'
    list_display = ('id', 'name', 'email', 'affiliation', 'preferred_type')
    list_filter = ('preferred_type',)


@admin.register(PhdDayRegistration)
class PhdDayRegistrationAdmin(admin.ModelAdmin):
    date_hierarchy = 'created_at'
    list_display = ('id', 'name', 'email', 'affiliation', 'country')
    search_fields = ('name', 'email')
