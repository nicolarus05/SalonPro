"""
Utilidad para verificar el token de Cloudflare Turnstile en formularios POST.
Se llama desde las vistas que procesan formularios públicos.
"""

import requests
from django.conf import settings


def verificar_turnstile(request):
    """
    Valida el token de Turnstile enviado en el formulario.
    Devuelve True si el token es válido o si Turnstile no está configurado (dev).
    """
    secret = settings.TURNSTILE_SECRET_KEY
    if not secret:
        # En desarrollo sin clave configurada, se permite pasar
        return True

    token = request.POST.get("cf-turnstile-response", "")
    if not token:
        return False

    response = requests.post(
        "https://challenges.cloudflare.com/turnstile/v0/siteverify",
        data={
            "secret": secret,
            "response": token,
            "remoteip": _get_client_ip(request),
        },
        timeout=10,
    )

    result = response.json()
    return result.get("success", False)


def _get_client_ip(request):
    """Obtiene la IP real del cliente considerando proxies."""
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        return x_forwarded_for.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR", "")
