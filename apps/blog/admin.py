from django.contrib import admin

from .models import Articulo, Categoria


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "slug")
    prepopulated_fields = {"slug": ("nombre",)}
    search_fields = ("nombre",)


@admin.register(Articulo)
class ArticuloAdmin(admin.ModelAdmin):
    list_display = ("titulo", "categoria", "estado", "publicado_en", "actualizado_en")
    list_filter = ("estado", "categoria", "publicado_en")
    search_fields = ("titulo", "extracto", "contenido")
    prepopulated_fields = {"slug": ("titulo",)}
    date_hierarchy = "publicado_en"
    ordering = ("-publicado_en",)
    fieldsets = (
        (None, {
            "fields": ("titulo", "slug", "categoria", "imagen_portada"),
        }),
        ("Contenido", {
            "fields": ("extracto", "contenido"),
        }),
        ("Publicación", {
            "fields": ("estado", "publicado_en"),
        }),
        ("SEO", {
            "classes": ("collapse",),
            "fields": ("meta_title", "meta_description"),
        }),
    )
