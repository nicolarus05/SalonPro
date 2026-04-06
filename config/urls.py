"""
URLs globales de SalonFlow.
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # CKEditor 5 (uploads de imágenes desde el editor)
    path("ckeditor5/", include("django_ckeditor_5.urls")),
    # Apps del proyecto (se irán añadiendo en Fase 2)
    # path("", include("apps.core.urls")),
    # path("blog/", include("apps.blog.urls", namespace="blog")),
    # path("planes/", include("apps.planes.urls", namespace="planes")),
    # path("contacto/", include("apps.contacto.urls")),
    # path("usuarios/", include("apps.usuarios.urls")),
    # path("newsletter/", include("apps.newsletter.urls")),
    # path("buscar/", include("apps.buscador.urls")),
]

# Servir archivos de media en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
