from django.contrib import messages
from django.shortcuts import redirect, render

from apps.core.email_service import notificar_nuevo_contacto
from apps.core.turnstile import verificar_turnstile

from .forms import ContactoForm


def contacto(request):
    """Formulario público de contacto."""
    if request.method == "POST":
        form = ContactoForm(request.POST)

        if not verificar_turnstile(request):
            messages.error(request, "Verificación antispam fallida. Inténtalo de nuevo.")
            return render(request, "contacto/contacto.html", {"form": form})

        if form.is_valid():
            nuevo_contacto = form.save()
            notificar_nuevo_contacto(nuevo_contacto)
            return redirect("contacto:gracias")
    else:
        form = ContactoForm()

    return render(request, "contacto/contacto.html", {"form": form})


def gracias(request):
    """Página de confirmación tras enviar el formulario de contacto."""
    return render(request, "contacto/gracias.html")
