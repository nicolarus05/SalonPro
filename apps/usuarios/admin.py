from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ("username", "email", "first_name", "last_name", "is_staff", "rgpd_aceptado", "date_joined")
    list_filter = ("is_staff", "is_superuser", "is_active", "rgpd_aceptado")
    search_fields = ("username", "email", "first_name", "last_name")
    ordering = ("-date_joined",)

    fieldsets = UserAdmin.fieldsets + (
        ("RGPD", {
            "fields": ("rgpd_aceptado", "rgpd_fecha_aceptacion"),
        }),
    )
    readonly_fields = ("rgpd_fecha_aceptacion", "date_joined", "last_login")
