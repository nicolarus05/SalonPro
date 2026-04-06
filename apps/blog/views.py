from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from .models import Articulo


def listado(request):
    """Listado paginado de artículos publicados."""
    articulos_qs = Articulo.objects.filter(
        estado=Articulo.PUBLICADO
    ).select_related("categoria")

    paginator = Paginator(articulos_qs, 6)
    page = request.GET.get("page")
    articulos = paginator.get_page(page)

    return render(request, "blog/listado.html", {"articulos": articulos})


def detalle(request, slug):
    """Detalle de un artículo del blog."""
    articulo = get_object_or_404(
        Articulo, slug=slug, estado=Articulo.PUBLICADO
    )
    return render(request, "blog/detalle.html", {"articulo": articulo})
