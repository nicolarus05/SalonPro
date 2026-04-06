from django.contrib import admin

from .models import BloqueTexto


@admin.register(BloqueTexto)
class BloqueTextoAdmin(admin.ModelAdmin):
    list_display = ("alias", "titulo", "actualizado_en")
    search_fields = ("alias", "titulo", "contenido")
    ordering = ("alias",)
