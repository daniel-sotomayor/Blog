# 01. Arquitectura y Modelos de Datos (Django ORM)

Este documento define el diseño de la base de datos relacional y los modelos de Django para soportar publicaciones de texto, frases motivacionales, imágenes, categorías, etiquetas, contacto y suscripciones al boletín.

---

## 1. Diagrama Entidad-Relación (ER)

```mermaid
erDiagram
    User ||--o{ Post : escribe
    Category ||--o{ Post : clasifica
    Post }o--o{ Tag : etiqueta
    Category ||--o{ Quote : agrupa

    User {
        int id PK
        string username
        string first_name
        string last_name
        string email
    }

    Category {
        int id PK
        string name
        string slug UK
        text description
        boolean is_active
    }

    Tag {
        int id PK
        string name
        string slug UK
    }

    Post {
        int id PK
        string title
        string slug UK
        text excerpt
        text content
        image cover_image
        string cover_alt
        int author_id FK
        int category_id FK
        string status
        boolean is_featured
        int reading_time
        datetime published_at
        datetime created_at
        datetime updated_at
        string meta_title
        string meta_description
    }

    Quote {
        int id PK
        text text
        string author_name
        image image
        int category_id FK
        boolean is_featured
        boolean is_published
        datetime created_at
    }

    NewsletterSubscriber {
        int id PK
        string email UK
        string name
        boolean is_active
        uuid unsubscribe_token
        datetime subscribed_at
    }

    ContactMessage {
        int id PK
        string name
        string email
        string subject
        text message
        boolean is_read
        datetime created_at
    }

    SiteSettings {
        int id PK
        string site_name
        string tagline
        text about_text
        image hero_image
        string contact_email
        string instagram_url
        string facebook_url
        string x_url
    }
```

---

## 2. Definición Detallada de Modelos

### 2.1. App `blog`

#### `Category` (Categorías)
Permite organizar las reflexiones e ideas (ej. *Motivación Diaria*, *Mindfulness*, *Hábitos*, *Propósito*).

- `name`: `CharField(max_length=80, unique=True, verbose_name="Nombre")`
- `slug`: `SlugField(max_length=100, unique=True, blank=True)` — generado automáticamente desde `name`.
- `description`: `TextField(blank=True, verbose_name="Descripción")`
- `is_active`: `BooleanField(default=True, verbose_name="Activa")`

#### `Tag` (Etiquetas)
Para temas transversales (ej. *resiliencia*, *productividad*, *gratitud*).

- `name`: `CharField(max_length=50, unique=True, verbose_name="Nombre")`
- `slug`: `SlugField(max_length=70, unique=True, blank=True)`

#### `Post` (Artículos y Reflexiones)
Núcleo editorial del sitio.

- `title`: `CharField(max_length=200, verbose_name="Título")`
- `slug`: `SlugField(max_length=220, unique=True, blank=True)`
- `excerpt`: `TextField(max_length=320, verbose_name="Resumen / Bajada")` — usado en tarjetas del Home y en `meta_description` si no se especifica otra.
- `content`: `CKEditor5Field("Contenido", config_name="extends")` — soporta texto enriquecido, citas destacadas, listas e imágenes embebidas.
- `cover_image`: `ImageField(upload_to="posts/%Y/%m/", blank=True, null=True, verbose_name="Imagen de portada")`
- `cover_alt`: `CharField(max_length=150, blank=True, verbose_name="Texto alternativo (SEO)")`
- `author`: `ForeignKey(User, on_delete=models.PROTECT, related_name="posts")`
- `category`: `ForeignKey(Category, on_delete=models.PROTECT, related_name="posts")`
- `tags`: `ManyToManyField(Tag, blank=True, related_name="posts")`
- `status`: `CharField(max_length=15, choices=[("draft", "Borrador"), ("published", "Publicado")], default="draft")`
- `is_featured`: `BooleanField(default=False, verbose_name="Destacado en inicio")`
- `reading_time`: `PositiveSmallIntegerField(default=1, editable=False, verbose_name="Minutos de lectura")` — calculado automáticamente al guardar (~200 palabras/minuto).
- `published_at`: `DateTimeField(null=True, blank=True, verbose_name="Fecha de publicación")`
- `created_at` / `updated_at`: `DateTimeField(auto_now_add=True)` / `DateTimeField(auto_now=True)`
- **Campos SEO opcionales:** `meta_title` (`max_length=70`), `meta_description` (`max_length=160`).

**Índices recomendados (`Meta.indexes`):**
- `models.Index(fields=["status", "-published_at"])` para acelerar las consultas de artículos publicados en el Home y listados.
- `models.Index(fields=["slug"])` para resolución rápida de URLs.

#### `Quote` (Frases Motivacionales e Imágenes)
Diseñado específicamente para publicar frases cortas e inspiradoras con o sin imagen, independientes de un artículo largo.

- `text`: `TextField(max_length=500, verbose_name="Frase")`
- `author_name`: `CharField(max_length=120, default="Anónimo", verbose_name="Autor de la frase")`
- `image`: `ImageField(upload_to="quotes/%Y/%m/", blank=True, null=True, verbose_name="Imagen opcional")`
- `category`: `ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name="quotes")`
- `is_featured`: `BooleanField(default=False, verbose_name="Destacar en inicio")`
- `is_published`: `BooleanField(default=True, verbose_name="Publicada")`
- `created_at`: `DateTimeField(auto_now_add=True)`

---

### 2.2. App `engagement`

#### `NewsletterSubscriber` (Suscriptores al Boletín)
- `email`: `EmailField(unique=True, verbose_name="Correo electrónico")`
- `name`: `CharField(max_length=100, blank=True, verbose_name="Nombre (opcional)")`
- `is_active`: `BooleanField(default=True, verbose_name="Suscripción activa")`
- `unsubscribe_token`: `UUIDField(default=uuid.uuid4, editable=False, unique=True)` — permite enlaces seguros de baja en un clic.
- `subscribed_at`: `DateTimeField(auto_now_add=True)`

#### `ContactMessage` (Mensajes de Contacto)
- `name`: `CharField(max_length=120, verbose_name="Nombre")`
- `email`: `EmailField(verbose_name="Correo electrónico")`
- `subject`: `CharField(max_length=180, verbose_name="Asunto")`
- `message`: `TextField(verbose_name="Mensaje")`
- `is_read`: `BooleanField(default=False, verbose_name="Leído")`
- `created_at`: `DateTimeField(auto_now_add=True)`

---

### 2.3. App `core`

#### `SiteSettings` (Configuración General del Sitio - Singleton)
Permite al administrador cambiar textos de portada, correo de contacto y enlaces a redes sociales desde el CMS sin tocar código.

- `site_name`: `CharField(max_length=100, default="Reflexiones y Motivación")`
- `tagline`: `CharField(max_length=200, blank=True)`
- `about_text`: `CKEditor5Field("Sobre nosotros", blank=True)`
- `hero_image`: `ImageField(upload_to="site/", blank=True, null=True)`
- `contact_email`: `EmailField(blank=True)`
- `instagram_url`, `facebook_url`, `x_url`: `URLField(blank=True)`

---

## 3. Reglas de Integridad y Automatización

1. **Slugs únicos automáticos:** Sobrescribir `save()` usando `django.utils.text.slugify` y verificando unicidad si ya existe un slug igual.
2. **Fecha de publicación automática:** Si `status` cambia a `"published"` y `published_at` está vacío, asignar `timezone.now()`.
3. **Cálculo de tiempo de lectura:** Limpiar etiquetas HTML de `content` (`strip_tags`), contar palabras y dividir entre `200` (mínimo `1` minuto).
4. **URLs canónicas (`get_absolute_url`):** Definir `get_absolute_url()` en `Post` y `Category` para facilitar enlaces en plantillas, botón "Ver en el sitio" del Admin y generación de `sitemap.xml`.
