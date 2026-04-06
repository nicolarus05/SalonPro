from django.db import models


class Contacto(models.Model):
    """
    Registro de mensajes enviados a través del formulario público de contacto.
    Incluye campos de consentimiento RGPD con timestamp.
    """

    nombre = models.CharField(max_length=150, verbose_name="Nombre")
    email = models.EmailField(verbose_name="Correo electrónico")
    telefono = models.CharField(
        max_length=20, blank=True, verbose_name="Teléfono (opcional)"
    )
    mensaje = models.TextField(verbose_name="Mensaje")
    rgpd_aceptado = models.BooleanField(
        default=False, verbose_name="Política de privacidad aceptada"
    )
    rgpd_fecha = models.DateTimeField(
        auto_now_add=True, verbose_name="Fecha de aceptación RGPD"
    )
    leido = models.BooleanField(default=False, verbose_name="Leído")
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Mensaje de Contacto"
        verbose_name_plural = "Mensajes de Contacto"
        ordering = ["-creado_en"]

    def __str__(self):
        return f"{self.nombre} — {self.email}"
