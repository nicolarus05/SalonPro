# Salon Hair Studio — Web Comercial y Captación de Leads

Plataforma web pública orientada a la presentación, generación de confianza y captación de clientes para el software SaaS **Salon Hair Studio** (gestión de salones de belleza).

**Fecha límite de lanzamiento:** 19 de Abril de 2026

---

## Tabla de Contenidos

- [Descripción del Proyecto](#descripción-del-proyecto)
- [Stack Tecnológico](#stack-tecnológico)
- [Integraciones y Servicios Externos](#integraciones-y-servicios-externos)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Instalación y Configuración Local](#instalación-y-configuración-local)
- [Variables de Entorno](#variables-de-entorno)
- [Estrategia Content-Last](#estrategia-content-last)
- [Hoja de Ruta (Sprint de 13 Días)](#hoja-de-ruta-sprint-de-13-días)
- [Despliegue en Producción](#despliegue-en-producción)

---

## Descripción del Proyecto

Salon Hair Studio es una web comercial de tipo **MVP** cuyo objetivo es convertir visitas en leads cualificados para el software SaaS homónimo de gestión de salones de belleza.

El alcance descarta deliberadamente pagos online, chats en vivo y paneles complejos para priorizar:

- Velocidad de despliegue en 13 días.
- Seguridad y cumplimiento del **RGPD**.
- SEO estructural desde el primer día.

El desarrollo sigue el enfoque ***Content-Last***: la arquitectura y la lógica se construyen primero; el contenido real se inyecta en los días previos al lanzamiento.

---

## Stack Tecnológico

| Capa | Tecnología |
|---|---|
| Lenguaje | Python 3.12 |
| Backend | Django 5.x |
| Frontend | Plantillas HTML + Tailwind CSS + JavaScript nativo |
| Editor Rich Text | CKEditor 5 (`django-ckeditor-5`) |
| Base de Datos | MySQL / MariaDB (nativa en IONOS/Plesk) |
| Hosting | IONOS gestionado con Plesk |
| Despliegue | Gunicorn / Passenger + HTTPS |

### Diseño Visual

| Elemento | Valor |
|---|---|
| Color principal (dorado) | `#D4AF37` — botones, acentos, highlights |
| Fondo principal | `#FAFAFA` — casi blanco, más elegante que `#FFFFFF` |
| Texto principal | `#1F2937` — Tailwind `gray-800`, evita el negro puro |
| Fondos secundarios / tarjetas | `#F3F4F6` — Tailwind `gray-100` |
| Titulares (H1, H2, H3) | **Playfair Display** — serif de lujo (Google Fonts) |
| Cuerpo y botones | **Inter** — sans-serif limpia y legible (Google Fonts) |

---

## Integraciones y Servicios Externos

| Servicio | Propósito |
|---|---|
| **Brevo** (plan gratuito, 300 emails/día) | Correos transaccionales: notificaciones de formularios y registros |
| **Cloudflare Turnstile** | Protección antispam invisible en todos los formularios públicos |
| **Google Analytics 4** | Analítica web integrada en la plantilla base |
| **Placehold.co** | Imágenes de placeholder durante el desarrollo |
| **Plesk Backup Manager** | Copias de seguridad semanales automatizadas |

---

## Estructura del Proyecto

```text
project/
├── config/             # URLs globales, settings.py, wsgi.py
├── apps/
│   ├── core/           # Plantillas estáticas dinámicas (BloquesTexto)
│   ├── contacto/       # Formularios y exportación de leads
│   ├── planes/         # Catálogo de precios y características
│   ├── blog/           # Artículos, SEO y categorías
│   ├── usuarios/       # CustomUser, registro y login comercial
│   ├── newsletter/     # Captación de suscriptores
│   └── buscador/       # Motor de búsqueda interno (Blog/Planes)
├── templates/          # HTML base e inclusiones globales
├── static/             # CSS compilados por Tailwind, JS e iconos
├── media/              # Uploads de usuarios/admin
├── manage.py
└── requirements.txt
```

### Decisiones de Arquitectura Relevantes

- **`CustomUser`** hereda de `AbstractUser`. Rol inicial único para separar leads de administradores. Al hacer login el usuario aterriza en `/usuarios/perfil/`, donde puede ver y editar sus datos y un banner estático de *"Próximamente: acceso al panel de control"*. No hay dashboard complejo en este MVP.
- **`BloqueTexto`** (app `core`): abstrae los textos de la Landing Page sin tocar HTML de producción. Se usa mediante la template tag `{% get_bloque_texto 'alias' %}`.
- **`Contactos` / `Newsletter`**: acción en el Django Admin para exportar registros en `.CSV`.
- **`Planes` / `Blog`**: campos Rich Text con **CKEditor 5** y campos SEO (`meta_title`, `meta_description`).
- **Seguridad:** contraseñas con mínimo 8 caracteres y una mayúscula (validadores Django). Campos booleanos de aceptación RGPD con timestamp en `contacto`, `newsletter` y `usuarios`.

### Páginas y Rutas Definitivas

| Ruta | Descripción |
|---|---|
| `/` | Inicio / Landing Page |
| `/caracteristicas/` | Explicación detallada del software |
| `/planes/` | Catálogo de precios |
| `/demo/` | Vídeo / capturas interactivas |
| `/blog/` | Listado de artículos |
| `/blog/<slug>/` | Detalle del artículo |
| `/sobre-nosotros/` | Equipo / misión |
| `/contacto/` | Formulario público |
| `/usuarios/registro/` | Registro de nuevo usuario |
| `/usuarios/login/` | Inicio de sesión |
| `/usuarios/perfil/` | Área privada ligera |
| `/legales/` | Aviso legal, privacidad y cookies |

---

## Instalación y Configuración Local

```bash
# 1. Clonar el repositorio
git clone https://github.com/nicolarus05/SalonPro.git
cd SalonPro

# 2. Crear y activar entorno virtual
python -m venv .venv
source .venv/bin/activate        # Linux / macOS
.venv\Scripts\activate           # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Aplicar migraciones
python manage.py migrate

# 5. Poblar la base de datos con datos de prueba
python manage.py poblar_bbdd

# 6. Lanzar el servidor de desarrollo
python manage.py runserver
```

---

## Variables de Entorno

Crea un archivo `.env` en la raíz del proyecto con las siguientes claves:

```env
SECRET_KEY=tu_clave_secreta_django
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Base de datos (MySQL / MariaDB)
DB_ENGINE=django.db.backends.mysql
DB_NAME=salonhairstudio_db
DB_USER=usuario
DB_PASSWORD=contraseña
DB_HOST=localhost
DB_PORT=3306

# Brevo — correos transaccionales
BREVO_API_KEY=tu_api_key_brevo
EMAIL_FROM=no-reply@salonhairstudio.com
EMAIL_ADMIN=hola@salonhairstudio.com

# Cloudflare Turnstile
TURNSTILE_SITE_KEY=tu_site_key
TURNSTILE_SECRET_KEY=tu_secret_key

# Google Analytics 4
GA4_MEASUREMENT_ID=G-XXXXXXXXXX
```

> **Importante:** antes del despliegue en producción, verifica el dominio `salonhairstudio.com` en los registros DNS de IONOS (registros SPF y DKIM) para que Brevo pueda firmar los correos salientes y no acaben en spam.

---

## Estrategia Content-Last

Dado el margen de 13 días, todo el código se programa **antes** de tener los textos y fotos definitivos:

- **`Faker`** — El comando `python manage.py poblar_bbdd` genera entradas de blog, planes y usuarios de prueba de forma automática.
- **`Placehold.co`** — Usado en las etiquetas `<img>` del HTML durante el desarrollo para verificar que el diseño funciona correctamente.
- **Carga real** — Los textos e imágenes definitivos se inyectan a través del Django Admin en los 3 días previos al lanzamiento.

---

## Hoja de Ruta (Sprint de 13 Días)

### Fase 1 — Backend, BBDD y Modelado `Días 1–4`

- [ ] Inicialización del proyecto y configuración de `settings.py`
- [ ] Creación del `CustomUser` y de todas las apps
- [ ] Construcción de modelos y migraciones (BBDD, BloquesTexto, SEO, etc.)
- [ ] Configuración avanzada del Django Admin (filtros, búsquedas, editor Rich Text, exportador CSV)
- [ ] Scripts de `Faker` para generación de contenido simulado

### Fase 2 — Lógica Pública e Integraciones `Días 5–7`

- [ ] Vistas y URLs de todas las páginas de la plataforma
- [ ] Lógica de autenticación (registro comercial y login)
- [ ] Integración de la API de **Brevo** para envío de notificaciones al administrador
- [ ] Implementación de **Cloudflare Turnstile** en formularios `POST`

### Fase 3 — Frontend y Maquetación `Días 8–10`

- [ ] Integración y configuración de Tailwind CSS
- [ ] Maquetación del sitio con `Placehold.co` y template tags del modelo `BloqueTexto`
- [ ] Integración del snippet de **Google Analytics 4**
- [ ] Generación del `sitemap.xml` dinámico

### Fase 4 — Despliegue Temprano `Día 11`

- [ ] Configuración del entorno de producción en IONOS con Plesk (variables de entorno, HTTPS, Gunicorn/Passenger)
- [ ] Primer despliegue con datos de `Faker`; verificación de formularios y correos en la nube
- [ ] Configuración de la copia de seguridad semanal desde el Backup Manager de Plesk

### Fase 5 — Contenido Final y Lanzamiento `Días 12–13`

- [ ] Purga de datos de `Faker` de la base de datos de producción
- [ ] Carga desde el Django Admin en producción:
  - Planes de precios definitivos
  - Posts de blog y FAQs reales
  - Claves de `BloquesTexto` (Landing, Sobre Nosotros, etc.)
  - Imágenes y recursos multimedia finales
- [ ] **Lanzamiento final — 19 de Abril de 2026** 🚀

---

## Despliegue en Producción

El servidor de producción es un VPS de **IONOS** gestionado mediante el panel **Plesk**.

- El dominio del SaaS y el de esta web comercial son **separados** para mantener aislamiento total.
- Los archivos de media se almacenan directamente en el disco duro del servidor.
- Las copias de seguridad se programan semanalmente desde el *Backup Manager* nativo de Plesk.

---

> **Nota:** este repositorio corresponde exclusivamente a la web comercial de captación de leads. El software SaaS Salon Hair Studio reside en un repositorio y dominio independientes.
