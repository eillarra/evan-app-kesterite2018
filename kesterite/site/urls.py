from django.contrib.flatpages.sitemaps import FlatPageSitemap
from django.contrib.flatpages.views import flatpage
from django.contrib.sitemaps import views as sitemap_views
from django.urls import path, re_path

import kesterite.site.views as views


sitemaps = {
    'pages': FlatPageSitemap
}

urlpatterns = [
    path('', flatpage, {'url': '/'}, name='homepage'),
    path('abstracts/', views.AbstractCreate.as_view(), name='abstracts'),
    path('phd-day/', flatpage, {'url': '/phd-day/'}, name='phd_day'),
    path('phd-day/registration/', views.PhdDayRegistrationCreate.as_view(), name='phd_day_registration'),
    path('venue/', flatpage, {'url': '/venue/'}, name='venue'),
    re_path(r'media/private(?P<path>((/\w+?)+/))(?P<filename>[\w.-]+)', views.FirewallView.as_view()),
    # Sitemap
    path('sitemap.xml', sitemap_views.index, {'sitemaps': sitemaps}),
    path('sitemap-<slug:section>.xml', sitemap_views.sitemap, {'sitemaps': sitemaps},
         name='django.contrib.sitemaps.views.sitemap'),
]
