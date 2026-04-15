from django.db.models import Q
from django.shortcuts import render

from apps.planes.models import Plan


def buscar(request):
    """Motor de búsqueda interno: busca en Planes."""
    query = request.GET.get("q", "").strip()
    resultados_planes = []

    if query:
        resultados_planes = Plan.objects.filter(
            Q(nombre__icontains=query)
            | Q(descripcion_corta__icontains=query),
            activo=True,
        )[:10]

    return render(request, "buscador/resultados.html", {
        "query": query,
        "planes": resultados_planes,
    })
