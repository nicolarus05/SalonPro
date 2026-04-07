from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from apps.blog.models import Articulo


class PaginasEstaticasSitemap(Sitemap):
    changefreq = "monthly"

    def items(self):
        return [
            "core:landing",
            "core:caracteristicas",
            "core:demo",
            "core:sobre_nosotros",
            "core:aviso_legal",
            "core:privacidad",
            "core:cookies",
            "planes:listado",
            "contacto:contacto",
            "blog:listado",
        ]

    def location(self, item):
        return reverse(item)

    def priority(self, item):
        if item == "core:landing":
            return 1.0
        return 0.8


class ArticuloSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.7

    def items(self):
        return Articulo.objects.filter(estado=Articulo.PUBLICADO)

    def lastmod(self, obj):
        return obj.actualizado_en
