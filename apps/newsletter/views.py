from urllib.parse import urlparse

from django.contrib import messages
from django.http import HttpResponseNotAllowed
from django.shortcuts import redirect

from apps.core.turnstile import verificar_turnstile

from .forms import NewsletterForm


def _safe_referer(request):
    """Devuelve el referer solo si es del mismo host; si no, '/'."""
    referer = request.META.get("HTTP_REFERER", "/")
    parsed = urlparse(referer)
    if parsed.netloc and parsed.netloc != request.get_host():
        return "/"
    return referer


def suscribir(request):
    """Procesa la suscripción al newsletter (POST only)."""
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    form = NewsletterForm(request.POST)

    if not verificar_turnstile(request):
        messages.error(request, "Verificación antispam fallida.")
        return redirect(_safe_referer(request))

    if form.is_valid():
        form.save()
        messages.success(request, "¡Te has suscrito correctamente al newsletter!")
    else:
        if "email" in form.errors and "unique" in str(form.errors["email"]):
            messages.info(request, "Este email ya está suscrito al newsletter.")
        else:
            messages.error(request, "Error al procesar la suscripción.")

    return redirect(_safe_referer(request))
