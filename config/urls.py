from django.contrib import admin
from django.urls import include, path

from core import site_config

admin.site.site_header = f"{site_config.BRAND_NAME} — administration"
admin.site.site_title = site_config.BRAND_NAME
admin.site.index_title = "Demandes et contenus"

urlpatterns = [
    path("gestion/", admin.site.urls),
    path("", include("core.urls")),
]
