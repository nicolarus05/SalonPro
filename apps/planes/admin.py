from django.contrib import admin

from .models import Caracteristica, Plan


class CaracteristicaInline(admin.TabularInline):
    model = Caracteristica
    extra = 3
    fields = ("texto", "incluido", "orden")


@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ("nombre", "precio_mensual", "precio_anual", "destacado", "activo", "orden")
    list_filter = ("activo", "destacado")
    search_fields = ("nombre", "descripcion_corta")
    prepopulated_fields = {"slug": ("nombre",)}
    inlines = [CaracteristicaInline]
    fieldsets = (
        (None, {
            "fields": ("nombre", "slug", "descripcion_corta", "precio_mensual", "precio_anual"),
        }),
        ("Contenido", {
            "fields": ("contenido",),
        }),
        ("Visibilidad", {
            "fields": ("destacado", "activo", "orden"),
        }),
        ("SEO", {
            "classes": ("collapse",),
            "fields": ("meta_title", "meta_description"),
        }),
    )
