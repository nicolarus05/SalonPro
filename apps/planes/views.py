from django.shortcuts import render

from .models import Plan


def listado(request):
    """Catálogo de planes de precios."""
    planes = Plan.objects.filter(activo=True).prefetch_related("caracteristicas")
    return render(request, "planes/listado.html", {"planes": planes})
