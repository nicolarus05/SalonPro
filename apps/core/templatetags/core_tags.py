from django import template
from django.utils.html import escape
from django.utils.safestring import mark_safe

from apps.core.models import BloqueTexto

register = template.Library()


@register.simple_tag
def get_bloque_texto(alias):
    """
    Devuelve el contenido de un BloqueTexto por su alias.
    Uso en plantillas:
        {% load core_tags %}
        {% get_bloque_texto 'hero_titulo' %}
    """
    try:
        bloque = BloqueTexto.objects.get(alias=alias)
        return mark_safe(bloque.contenido)
    except BloqueTexto.DoesNotExist:
        alias_seguro = escape(alias)
        return mark_safe(
            f'<span style="color:red;">[Bloque &quot;{alias_seguro}&quot; no configurado]</span>'
        )
