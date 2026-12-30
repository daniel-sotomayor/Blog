# 03. Guía Técnica de Implementación en Django

Esta guía sirve como referencia paso a paso para que el equipo de desarrollo construya el proyecto desde cero siguiendo buenas prácticas de Django.

---

## 1. Estructura de Directorios del Proyecto

```text
blog_motivacional/
├── .env.example                # Variables de entorno de ejemplo
├── .gitignore
├── build.sh                    # Script de build para producción (Render)
├── render.yaml                 # Blueprint de despliegue
├── manage.py
├── requirements.txt
├── config/
│   ├── __init__.py
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py             # Configuración común
│   │   ├── local.py            # Desarrollo (DEBUG=True, SQLite)
│   │   └── production.py       # Producción (PostgreSQL, HTTPS, WhiteNoise)
│   ├── urls.py                 # Rutas principales + media en desarrollo + sitemap
│   ├── asgi.py
│   └── wsgi.py
├── apps/
│   ├── core/
│   │   ├── models.py           # SiteSettings
│   │   ├── context_processors.py # Inyecta site_settings y categorías globales
│   │   ├── views.py            # HomeView, AboutView
│   │   └── urls.py
│   ├── blog/
│   │   ├── models.py           # Category, Tag, Post, Quote
│   │   ├── admin.py            # Configuración CMS personalizada
│   │   ├── views.py            # PostListView, PostDetailView, QuoteListView
│   │   ├── sitemaps.py         # PostSitemap
│   │   └── urls.py
│   └── engagement/
│       ├── models.py           # NewsletterSubscriber, ContactMessage
│       ├── forms.py            # ContactForm (con honeypot), NewsletterForm
│       ├── admin.py            # Exportación CSV, marcar leídos
│       ├── views.py            # ContactView, NewsletterSubscribeView, UnsubscribeView
│       └── urls.py
├── templates/
│   ├── base.html               # Layout global, SEO/OG, navbar, footer + newsletter
│   ├── includes/
│   │   ├── _navbar.html
│   │   ├── _footer.html
│   │   ├── _share_buttons.html # Botones de compartir en redes sociales
│   │   └── _pagination.html
│   ├── core/
│   │   ├── home.html
│   │   └── about.html
│   ├── blog/
│   │   ├── post_list.html
│   │   ├── post_detail.html
│   │   └── quote_list.html
│   └── engagement/
│       ├── contact.html
│       └── unsubscribe_done.html
└── static/
    ├── css/
    ├── js/
    │   └── share.js            # Copiar enlace al portapapeles
    └── img/
```

---

## 2. Dependencias Base (`requirements.txt`)

```text
Django>=5.1,<5.2
django-unfold>=0.40
django-ckeditor-5>=0.2.15
Pillow>=10.4
python-decouple>=3.8
dj-database-url>=2.2
psycopg2-binary>=2.9
whitenoise>=6.7
gunicorn>=23.0
uvicorn>=0.30
```

*Nota:* Si se despliega en plataformas con almacenamiento efímero (como Render Free), agregar `django-storages` o `django-cloudinary-storage` para persistir archivos `MEDIA_URL` (imágenes subidas desde el CMS).

---

## 3. Configuración Inicial y Variables de Entorno

### `.env.example`
```env
DJANGO_SETTINGS_MODULE=config.settings.local
SECRET_KEY=cambia-esta-clave-secreta-en-produccion
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
DATABASE_URL=sqlite:///db.sqlite3
EMAIL_HOST=smtp.resend.com
EMAIL_PORT=587
EMAIL_HOST_USER=resend
EMAIL_HOST_PASSWORD=tu-api-key
DEFAULT_FROM_EMAIL=no-reply@tudominio.com
```

### Puntos Clave en `config/settings/base.py`
1. **Localización:**
   ```python
   LANGUAGE_CODE = "es"
   TIME_ZONE = "America/Lima"  # Ajustar según ubicación del cliente
   USE_I18N = True
   USE_TZ = True
   ```
2. **Context Processor Global (`apps.core.context_processors.site_context`):**
   Inyectar en todos los templates `site_settings`, `nav_categories` (categorías activas) y `newsletter_form` para que el formulario del footer funcione en cualquier página.
3. **Configuración de Media y Estáticos:**
   - `STATIC_URL = "/static/"`
   - `STATIC_ROOT = BASE_DIR / "staticfiles"`
   - `MEDIA_URL = "/media/"`
   - `MEDIA_ROOT = BASE_DIR / "media"`

---

## 4. Diseño de Rutas (`urls.py`)

| Ruta | Vista | Nombre | Descripción |
| :--- | :--- | :--- | :--- |
| `/` | `HomeView` | `core:home` | Frases destacadas + últimos 6 artículos + newsletter. |
| `/acerca-de/` | `AboutView` | `core:about` | Historia y propósito del blog. |
| `/articulos/` | `PostListView` | `blog:post_list` | Listado paginado con búsqueda `?q=` y filtros. |
| `/articulos/categoria/<slug>/` | `PostListView` | `blog:category_list` | Artículos filtrados por categoría. |
| `/articulos/etiqueta/<slug>/` | `PostListView` | `blog:tag_list` | Artículos filtrados por etiqueta. |
| `/articulos/<slug>/` | `PostDetailView` | `blog:post_detail` | Lectura completa, compartir y relacionados. |
| `/frases/` | `QuoteListView` | `blog:quote_list` | Galería de frases motivacionales. |
| `/contacto/` | `ContactView` | `engagement:contact` | Formulario de contacto. |
| `/boletin/suscribir/` | `NewsletterSubscribeView` | `engagement:subscribe` | Endpoint POST para suscripción. |
| `/boletin/baja/<uuid:token>/` | `UnsubscribeView` | `engagement:unsubscribe` | Baja segura del boletín. |
| `/sitemap.xml` | `sitemap` | `django.contrib.sitemaps.views.sitemap` | Mapa del sitio para buscadores. |
| `/admin/` | `admin.site.urls` | `admin` | Panel CMS. |

---

## 5. Seguridad y Rendimiento

- **Consultas optimizadas:** Usar `select_related("author", "category")` y `prefetch_related("tags")` en `PostListView` y `HomeView` para evitar problemas N+1.
- **Seguridad en producción (`production.py`):**
  - `SECURE_SSL_REDIRECT = True`
  - `SESSION_COOKIE_SECURE = True`
  - `CSRF_COOKIE_SECURE = True`
  - `SECURE_HSTS_SECONDS = 31536000`
- **Validación de subidas:** Limitar extensiones permitidas en imágenes (`.jpg`, `.jpeg`, `.png`, `.webp`) y tamaño máximo recomendado (ej. 5 MB).
- **Anti-spam en formularios:** Token CSRF obligatorio + campo *honeypot* (`website = forms.CharField(required=False, widget=forms.HiddenInput)`).

---

## 6. Plan de Pruebas (`tests/`)

Antes de pasar a producción, cubrir al menos:
1. **Modelos:** Generación única de `slug`, cálculo de `reading_time`, asignación automática de `published_at`.
2. **Vistas públicas:** Código HTTP 200 en Home, listado, detalle de artículo publicado y 404 en artículos en borrador (`status="draft"`).
3. **Búsqueda y filtros:** Filtrado correcto por categoría, etiqueta y query `?q=`.
4. **Formularios:** Envío válido de contacto (crea registro en BD), bloqueo de *honeypot*, suscripción al boletín y manejo de correos duplicados sin error 500.
5. **Admin:** Acceso restringido a usuarios `is_staff=True`.
