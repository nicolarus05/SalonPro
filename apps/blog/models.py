from django.db import models
from django.urls import reverse
from django_ckeditor_5.fields import CKEditor5Field


class Categoria(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    slug = models.SlugField(unique=True)
    descripcion = models.CharField(
        max_length=255, blank=True, verbose_name="Descripción breve"
    )

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Articulo(models.Model):
    BORRADOR = "borrador"
    PUBLICADO = "publicado"
    ESTADO_CHOICES = [
        (BORRADOR, "Borrador"),
        (PUBLICADO, "Publicado"),
    ]

    titulo = models.CharField(max_length=255, verbose_name="Título")
    slug = models.SlugField(unique=True, max_length=255)
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="articulos",
        verbose_name="Categoría",
    )
    imagen_portada = models.ImageField(
        upload_to="blog/",
        blank=True,
        verbose_name="Imagen de portada",
    )
    extracto = models.TextField(
        max_length=400,
        verbose_name="Extracto",
        help_text="Resumen breve que aparece en los listados (máx. 400 caracteres).",
    )
    contenido = CKEditor5Field(
        config_name="extends", verbose_name="Contenido"
    )
    estado = models.CharField(
        max_length=20,
        choices=ESTADO_CHOICES,
        default=BORRADOR,
        verbose_name="Estado",
    )
    meta_title = models.CharField(
        max_length=70, blank=True, verbose_name="Meta Title (SEO)"
    )
    meta_description = models.CharField(
        max_length=160, blank=True, verbose_name="Meta Description (SEO)"
    )
    publicado_en = models.DateTimeField(
        null=True, blank=True, verbose_name="Fecha de publicación"
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Artículo"
        verbose_name_plural = "Artículos"
        ordering = ["-publicado_en"]

    def __str__(self):
        return self.titulo

    def get_absolute_url(self):
        return reverse("blog:detalle", args=[self.slug])
