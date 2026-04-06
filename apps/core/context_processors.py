from django.conf import settings


def global_settings(request):
    """Inyecta configuraciones globales en todas las plantillas."""
    return {
        "ga4_id": settings.GA4_MEASUREMENT_ID,
        "turnstile_site_key": settings.TURNSTILE_SITE_KEY,
    }
