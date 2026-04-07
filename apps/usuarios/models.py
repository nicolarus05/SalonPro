from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    """
    Usuario personalizado de Salon Hair Studio.
    Extiende AbstractUser añadiendo los campos de consentimiento RGPD.
    En esta fase MVP, el registro crea un lead caliente en la base de datos.
    """

    rgpd_aceptado = models.BooleanField(
        default=False,
        verbose_name="RGPD aceptado",
    )
    rgpd_fecha_aceptacion = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Fecha de aceptación RGPD",
    )

    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"

    def __str__(self):
        return self.email or self.username
