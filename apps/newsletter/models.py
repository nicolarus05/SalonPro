from django.db import models


class Suscriptor(models.Model):
    """
    Registro de usuarios suscritos al newsletter de Salon Hair Studio.
    Incluye campos RGPD con timestamp.
    """

    email = models.EmailField(unique=True, verbose_name="Correo electrónico")
    nombre = models.CharField(max_length=150, blank=True, verbose_name="Nombre")
    rgpd_aceptado = models.BooleanField(
        default=False, verbose_name="Política de privacidad aceptada"
    )
    rgpd_fecha = models.DateTimeField(
        auto_now_add=True, verbose_name="Fecha de aceptación RGPD"
    )
    activo = models.BooleanField(default=True, verbose_name="Activo")
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Suscriptor"
        verbose_name_plural = "Suscriptores"
        ordering = ["-creado_en"]

    def __str__(self):
        return self.email
