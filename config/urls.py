"""
URLs globales de Salon Hair Studio.
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path

from .sitemaps import ArticuloSitemap, PaginasEstaticasSitemap

sitemaps = {
    "paginas": PaginasEstaticasSitemap,
    "articulos": ArticuloSitemap,
}

urlpatterns = [
    path("admin/", admin.site.urls),
    path(
        "sitemap.xml",
        sitemap,
        {"sitemaps": sitemaps},
        name="django.contrib.sitemaps.views.sitemap",
    ),
    # CKEditor 5 (uploads de imágenes desde el editor)
    path("ckeditor5/", include("django_ckeditor_5.urls")),
    # Apps del proyecto
    path("", include("apps.core.urls")),
    path("blog/", include("apps.blog.urls")),
    path("planes/", include("apps.planes.urls")),
    path("contacto/", include("apps.contacto.urls")),
    path("usuarios/", include("apps.usuarios.urls")),
    path("newsletter/", include("apps.newsletter.urls")),
    path("buscar/", include("apps.buscador.urls")),
]

# Servir archivos de media en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
