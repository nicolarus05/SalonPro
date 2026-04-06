from django.db.models import Q
from django.shortcuts import render

from apps.blog.models import Articulo
from apps.planes.models import Plan


def buscar(request):
    """Motor de búsqueda interno: busca en Blog y Planes."""
    query = request.GET.get("q", "").strip()
    resultados_blog = []
    resultados_planes = []

    if query:
        resultados_blog = Articulo.objects.filter(
            Q(titulo__icontains=query)
            | Q(extracto__icontains=query)
            | Q(contenido__icontains=query),
            estado=Articulo.PUBLICADO,
        ).select_related("categoria")[:20]

        resultados_planes = Plan.objects.filter(
            Q(nombre__icontains=query)
            | Q(descripcion_corta__icontains=query),
            activo=True,
        )[:10]

    return render(request, "buscador/resultados.html", {
        "query": query,
        "resultados_blog": resultados_blog,
        "resultados_planes": resultados_planes,
    })
