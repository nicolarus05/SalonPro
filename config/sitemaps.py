from django.contrib.sitemaps import Sitemap
from django.urls import reverse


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
        ]

    def location(self, item):
        return reverse(item)

    def priority(self, item):
        if item == "core:landing":
            return 1.0
        return 0.8
