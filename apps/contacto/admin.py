import csv
import datetime

from django.contrib import admin
from django.http import HttpResponse

from .models import Contacto


def exportar_contactos_csv(modeladmin, request, queryset):
    """Acción del Admin: exporta los contactos seleccionados a CSV."""
    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response.write("\ufeff")  # BOM UTF-8 para compatibilidad con Excel
    fecha = datetime.date.today().isoformat()
    response["Content-Disposition"] = f'attachment; filename="contactos_{fecha}.csv"'

    writer = csv.writer(response)
    writer.writerow(["Nombre", "Email", "Teléfono", "Mensaje", "RGPD", "Fecha"])
    for obj in queryset:
        writer.writerow(
            [
                obj.nombre,
                obj.email,
                obj.telefono,
                obj.mensaje,
                "Sí" if obj.rgpd_aceptado else "No",
                obj.creado_en.strftime("%Y-%m-%d %H:%M"),
            ]
        )
    return response


exportar_contactos_csv.short_description = "Exportar seleccionados a CSV"


@admin.register(Contacto)
class ContactoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "email", "telefono", "leido", "rgpd_aceptado", "creado_en")
    list_filter = ("leido", "rgpd_aceptado", "creado_en")
    search_fields = ("nombre", "email", "telefono", "mensaje")
    readonly_fields = ("creado_en", "rgpd_fecha")
    ordering = ("-creado_en",)
    actions = [exportar_contactos_csv]
