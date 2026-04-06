from django.db import models


class BloqueTexto(models.Model):
    """
    Abstrae los textos de la Landing Page y otras páginas estáticas.
    Permite editar contenido desde el Admin sin tocar el HTML de producción.
    Uso en plantillas: {% get_bloque_texto 'alias' %}
    """

    alias = models.SlugField(
        max_length=100,
        unique=True,
        help_text="Identificador único, p.ej.: 'hero_titulo', 'sobre_nosotros_parrafo'",
    )
    titulo = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Título (referencia interna)",
    )
    contenido = models.TextField(verbose_name="Contenido")
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Bloque de Texto"
        verbose_name_plural = "Bloques de Texto"
        ordering = ["alias"]

    def __str__(self):
        return f"{self.alias} — {self.titulo}" if self.titulo else self.alias
