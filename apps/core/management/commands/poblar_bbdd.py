"""
Comando de gestión: poblar_bbdd
Genera datos de prueba usando Faker para el desarrollo Content-Last.

Uso:
    python manage.py poblar_bbdd              # crea todo
    python manage.py poblar_bbdd --limpiar    # borra datos fake antes de crear
"""

import random

from django.core.management.base import BaseCommand
from django.utils.text import slugify
from faker import Faker

fake = Faker("es_ES")


class Command(BaseCommand):
    help = "Pobla la base de datos con datos simulados para desarrollo (Faker)."

    def add_arguments(self, parser):
        parser.add_argument(
            "--limpiar",
            action="store_true",
            help="Elimina los datos de prueba existentes antes de crear nuevos.",
        )
        parser.add_argument(
            "--planes",
            type=int,
            default=3,
            help="Número de planes a crear (por defecto: 3).",
        )

    def handle(self, *args, **options):
        from apps.planes.models import Caracteristica, Plan

        if options["limpiar"]:
            self.stdout.write("  Limpiando datos de prueba...")
            Plan.objects.all().delete()
            self.stdout.write(self.style.WARNING("  Datos eliminados."))

        self._crear_planes(Plan, Caracteristica, options["planes"])

        self.stdout.write(self.style.SUCCESS("\n  Base de datos poblada correctamente."))

    # ------------------------------------------------------------------
    # Planes
    # ------------------------------------------------------------------
    def _crear_planes(self, Plan, Caracteristica, cantidad):
        nombres_base = ["Básico", "Profesional", "Premium", "Enterprise", "Starter"]
        creados = 0

        for i in range(cantidad):
            nombre = nombres_base[i % len(nombres_base)]
            slug = self._slug_unico(nombre, Plan)
            precio_m = round(random.uniform(19, 99), 2)
            precio_a = round(precio_m * 10, 2)  # 2 meses gratis al facturar anual

            plan = Plan.objects.create(
                nombre=nombre,
                slug=slug,
                descripcion_corta=fake.sentence(nb_words=10),
                precio_mensual=precio_m,
                precio_anual=precio_a,
                destacado=(i == 1),  # el segundo plan es "Recomendado"
                activo=True,
                orden=i,
                meta_title=f"Plan {nombre} — Salon Hair Studio",
                meta_description=fake.sentence(nb_words=20)[:160],
            )

            # Características del plan
            features = [
                "Gestión de citas online",
                "Panel de empleados",
                "Recordatorios por SMS",
                "Informes de ventas",
                "Soporte por email",
                "Acceso desde móvil",
                "Integración con Google Calendar",
                "Copias de seguridad automáticas",
            ]
            for j, texto in enumerate(features):
                incluido = j < (4 + i)  # más características en planes superiores
                Caracteristica.objects.create(
                    plan=plan, texto=texto, incluido=incluido, orden=j
                )

            creados += 1
            self.stdout.write(f"  Plan creado: {plan.nombre} ({plan.precio_mensual}€/mes)")

        self.stdout.write(self.style.SUCCESS(f"  {creados} planes creados."))

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    @staticmethod
    def _slug_unico(texto, modelo):
        """Genera un slug único añadiendo un sufijo numérico si ya existe."""
        base = slugify(texto)[:200]
        slug = base
        contador = 1
        while modelo.objects.filter(slug=slug).exists():
            slug = f"{base}-{contador}"
            contador += 1
        return slug
