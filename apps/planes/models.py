from django.db import models
from django_ckeditor_5.fields import CKEditor5Field


class Plan(models.Model):
    """
    Plan de precios del software Salon Hair Studio.
    Incluye campos SEO y contenido enriquecido con CKEditor 5.
    """

    nombre = models.CharField(max_length=150, verbose_name="Nombre del plan")
    slug = models.SlugField(unique=True)
    descripcion_corta = models.CharField(
        max_length=300, verbose_name="Descripción corta"
    )
    precio_mensual = models.DecimalField(
        max_digits=8, decimal_places=2, verbose_name="Precio mensual (€)"
    )
    precio_anual = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name="Precio anual (€)",
        help_text="Opcional. Si se rellena, se muestra el ahorro al facturar anualmente.",
    )
    contenido = CKEditor5Field(
        config_name="extends",
        blank=True,
        verbose_name="Contenido detallado",
    )
    destacado = models.BooleanField(
        default=False,
        verbose_name="Plan destacado",
        help_text="Marca este plan con una etiqueta de 'Recomendado'.",
    )
    activo = models.BooleanField(default=True, verbose_name="Activo")
    orden = models.PositiveSmallIntegerField(
        default=0, verbose_name="Orden de visualización"
    )
    meta_title = models.CharField(
        max_length=70, blank=True, verbose_name="Meta Title (SEO)"
    )
    meta_description = models.CharField(
        max_length=160, blank=True, verbose_name="Meta Description (SEO)"
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Plan"
        verbose_name_plural = "Planes"
        ordering = ["orden", "precio_mensual"]

    def __str__(self):
        return self.nombre


class Caracteristica(models.Model):
    """
    Característica o línea de detalle de un plan de precios.
    Permite mostrar ✓ incluido o ✕ no incluido.
    """

    plan = models.ForeignKey(
        Plan,
        on_delete=models.CASCADE,
        related_name="caracteristicas",
        verbose_name="Plan",
    )
    texto = models.CharField(max_length=255, verbose_name="Texto")
    incluido = models.BooleanField(default=True, verbose_name="Incluido")
    orden = models.PositiveSmallIntegerField(
        default=0, verbose_name="Orden de visualización"
    )

    class Meta:
        verbose_name = "Característica"
        verbose_name_plural = "Características"
        ordering = ["orden"]

    def __str__(self):
        estado = "✓" if self.incluido else "✕"
        return f"{estado} {self.texto} ({self.plan.nombre})"
