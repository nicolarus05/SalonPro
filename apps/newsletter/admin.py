import csv
import datetime

from django.contrib import admin
from django.http import HttpResponse

from .models import Suscriptor


def exportar_suscriptores_csv(modeladmin, request, queryset):
    """Acción del Admin: exporta los suscriptores seleccionados a CSV."""
    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response.write("\ufeff")  # BOM UTF-8 para compatibilidad con Excel
    fecha = datetime.date.today().isoformat()
    response["Content-Disposition"] = (
        f'attachment; filename="suscriptores_{fecha}.csv"'
    )

    writer = csv.writer(response)
    writer.writerow(["Email", "Nombre", "Activo", "RGPD", "Fecha"])
    for obj in queryset:
        writer.writerow(
            [
                obj.email,
                obj.nombre,
                "Sí" if obj.activo else "No",
                "Sí" if obj.rgpd_aceptado else "No",
                obj.creado_en.strftime("%Y-%m-%d %H:%M"),
            ]
        )
    return response


exportar_suscriptores_csv.short_description = "Exportar seleccionados a CSV"


@admin.register(Suscriptor)
class SuscriptorAdmin(admin.ModelAdmin):
    list_display = ("email", "nombre", "activo", "rgpd_aceptado", "creado_en")
    list_filter = ("activo", "rgpd_aceptado", "creado_en")
    search_fields = ("email", "nombre")
    readonly_fields = ("creado_en", "rgpd_fecha")
    ordering = ("-creado_en",)
    actions = [exportar_suscriptores_csv]
