from django.shortcuts import render

from apps.newsletter.forms import NewsletterForm


def landing(request):
    """Página principal / Landing Page."""
    return render(request, "core/landing.html", {
        "newsletter_form": NewsletterForm(),
    })


def caracteristicas(request):
    """Explicación detallada del software."""
    return render(request, "core/caracteristicas.html")


def demo(request):
    """Página con vídeo/capturas interactivas."""
    return render(request, "core/demo.html")


def sobre_nosotros(request):
    """Equipo y misión."""
    return render(request, "core/sobre_nosotros.html")


def aviso_legal(request):
    """Aviso legal."""
    return render(request, "core/legales/aviso_legal.html")


def privacidad(request):
    """Política de privacidad."""
    return render(request, "core/legales/privacidad.html")


def cookies(request):
    """Política de cookies."""
    return render(request, "core/legales/cookies.html")
