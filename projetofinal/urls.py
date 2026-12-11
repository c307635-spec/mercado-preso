"""
URL configuration for projetofinal project.
"""
from pathlib import Path

from django.conf import settings
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve


def servir_media(request, path):
    """Serve arquivos enviados em runtime (MEDIA_ROOT) ou empacotados (BUNDLED_MEDIA_ROOT)."""
    if (Path(settings.MEDIA_ROOT) / path).is_file():
        return serve(request, path, document_root=settings.MEDIA_ROOT)
    return serve(request, path, document_root=settings.BUNDLED_MEDIA_ROOT)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('loja.urls')),
    re_path(r'^media/(?P<path>.*)$', servir_media),
]

if settings.DEBUG:
    urlpatterns += [
        path('__reload__/', include('django_browser_reload.urls')),
    ]
