from django.contrib import messages
from django.shortcuts import redirect

from apps.core.turnstile import verificar_turnstile

from .forms import NewsletterForm


def suscribir(request):
    """Procesa la suscripción al newsletter (POST only)."""
    if request.method == "POST":
        form = NewsletterForm(request.POST)

        if not verificar_turnstile(request):
            messages.error(request, "Verificación antispam fallida.")
            return redirect(request.META.get("HTTP_REFERER", "/"))

        if form.is_valid():
            form.save()
            messages.success(request, "¡Te has suscrito correctamente al newsletter!")
        else:
            if "email" in form.errors and "unique" in str(form.errors["email"]):
                messages.info(request, "Este email ya está suscrito al newsletter.")
            else:
                messages.error(request, "Error al procesar la suscripción.")

    return redirect(request.META.get("HTTP_REFERER", "/"))
