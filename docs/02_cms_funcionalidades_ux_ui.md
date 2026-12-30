# 02. CMS, Funcionalidades y Diseño UX/UI Responsive

Este documento detalla cómo se cumplen los requisitos funcionales y de experiencia de usuario del proyecto utilizando Django.

---

## 1. Sistema de Gestión de Contenidos (CMS) en Django

En lugar de instalar un CMS pesado externo, se aprovechará el **Django Admin** enriquecido para ofrecer una experiencia limpia, en español y orientada a editores no técnicos:

### Paquetes recomendados
- **`django-unfold`** (o `django-jazzmin`): Moderniza el panel de administración con diseño responsive, barra lateral clara, modo claro/oscuro y tarjetas visuales.
- **`django-ckeditor-5`**: Editor WYSIWYG intuitivo (negritas, subtítulos, citas `blockquote`, listas, enlaces e inserción de imágenes dentro del texto).

### Personalización clave del Admin
- **Idioma y zona horaria:** `LANGUAGE_CODE = "es"` y `TIME_ZONE` ajustada al cliente.
- **Acciones rápidas en lote:**
  - En `PostAdmin`: *"Publicar artículos seleccionados"*, *"Pasar a borrador"*, *"Marcar como destacado"*.
  - En `QuoteAdmin`: *"Destacar frases seleccionadas"*, *"Publicar / Ocultar"*.
  - En `ContactMessageAdmin`: *"Marcar como leído"*.
  - En `NewsletterSubscriberAdmin`: *"Exportar suscriptores activos a CSV"*.
- **Vista previa y miniaturas:** Mostrar miniatura de `cover_image` en el listado de artículos y frases, y botón **"Ver en el sitio"** (`view_on_site`) en cada entrada publicada.
- **Permisos por rol:** Crear un grupo **"Editores"** con permisos para crear/editar `Post`, `Quote`, `Category` y `Tag`, sin acceso a configuraciones críticas de usuarios o sistema.

---

## 2. Arquitectura de Información y Diseño UX/UI

### Principios Estéticos
- **Enfoque editorial minimalista y cálido:** Fondos suaves (blanco hueso `#FAFAFA` / crema sutil), texto principal de alto contraste (`#1F2937`), un color de acento inspirador (ej. índigo sereno o terracota/ámbar cálido) y amplio espacio en blanco.
- **Tipografía:** Combinación de fuente *Serif* elegante para títulos y citas destacadas (ej. `Playfair Display` o `Lora`) con *Sans-Serif* legible para cuerpo de texto e interfaz (ej. `Inter` o `Plus Jakarta Sans`).
- **Lectura cómoda:** Ancho máximo de columna de lectura (`max-w-3xl` / ~68-72 caracteres por línea) e interlineado generoso (`1.75`).

### Mapa de Navegación (Sitemap Funcional)
1. **Inicio (`/`):**
   - **Hero / Frase Destacada:** Frase motivacional principal con autor, opción de cambiar a otra frase destacada o compartirla directamente.
   - **Últimos Artículos:** Cuadrícula responsive (1 columna en móvil, 2 en tablet, 3 en escritorio) con imagen, categoría, título, resumen, tiempo de lectura y fecha.
   - **Banner de Suscripción al Boletín:** Bloque claro con campo de correo y botón *"Quiero recibir inspiración"*.
2. **Artículos / Reflexiones (`/articulos/`):**
   - Buscador por palabra clave (`?q=...`), filtro por categoría y etiquetas, con paginación limpia.
3. **Detalle de Artículo (`/articulos/<slug>/`):**
   - Encabezado con categoría, título, fecha, autor y tiempo de lectura.
   - Imagen de portada optimizada.
   - Cuerpo de la reflexión.
   - **Barra de compartir en redes sociales.**
   - Artículos relacionados (misma categoría).
4. **Frases (`/frases/`):**
   - Muro o galería de tarjetas con frases motivacionales (texto + imagen opcional) listas para compartir.
5. **Sobre Nosotros (`/acerca-de/`):**
   - Propósito del proyecto y mensaje de bienvenida (editable desde `SiteSettings`).
6. **Contacto (`/contacto/`):**
   - Formulario limpio con validación amigable y mensajes de confirmación.

---

## 3. Diseño 100% Adaptable (Responsive)

Se implementará bajo enfoque **Mobile-First** usando **Tailwind CSS** (o Bootstrap 5):

| Dispositivo | Breakpoint | Comportamiento Clave |
| :--- | :--- | :--- |
| **Móvil** | `< 640px` | Menú hamburguesa colapsable, tarjetas en 1 columna, botones de compartir táctiles de tamaño mínimo `44x44px`. |
| **Tablet** | `640px – 1024px` | Cuadrícula de 2 columnas, tipografía escalada, barra de navegación compacta. |
| **Escritorio** | `> 1024px` | Cuadrícula de 3 columnas en listados, menú horizontal completo, barra lateral o flotante de compartir en detalle de artículo. |

---

## 4. Botones para Compartir en Redes Sociales y SEO Social

### Compartir sin librerías pesadas (Privacidad y Velocidad)
En lugar de scripts de terceros que ralentizan la carga o rastrean al usuario, se usarán enlaces directos nativos (`<a>` con `target="_blank" rel="noopener noreferrer"`) y un pequeño script JS para copiar enlace:

- **WhatsApp:** `https://api.whatsapp.com/send?text={{ title|urlencode }}%20{{ absolute_url|urlencode }}`
- **X (Twitter):** `https://twitter.com/intent/tweet?text={{ title|urlencode }}&url={{ absolute_url|urlencode }}`
- **Facebook:** `https://www.facebook.com/sharer/sharer.php?u={{ absolute_url|urlencode }}`
- **LinkedIn:** `https://www.linkedin.com/sharing/share-offsite/?url={{ absolute_url|urlencode }}`
- **Copiar enlace:** Botón con `navigator.clipboard.writeText(...)` y feedback visual *"¡Enlace copiado!"*.

### Metadatos Open Graph y Twitter Cards
En `base.html`, cada artículo inyectará dinámicamente sus meta tags para que al compartir en WhatsApp, Facebook o LinkedIn aparezca la imagen de portada, el título y el resumen:

```html
<meta property="og:type" content="article" />
<meta property="og:title" content="{{ post.meta_title|default:post.title }}" />
<meta property="og:description" content="{{ post.meta_description|default:post.excerpt }}" />
<meta property="og:url" content="{{ request.build_absolute_uri }}" />
{% if post.cover_image %}
<meta property="og:image" content="{{ request.scheme }}://{{ request.get_host }}{{ post.cover_image.url }}" />
{% endif %}
<meta name="twitter:card" content="summary_large_image" />
```

---

## 5. Formulario de Contacto y Boletín (Newsletter)

### Formulario de Contacto
- Campos: Nombre, Correo electrónico, Asunto, Mensaje.
- **Protección anti-spam:** Token CSRF nativo de Django + campo *honeypot* oculto por CSS (si un bot lo llena, se descarta silenciosamente).
- Al enviar: Guarda en `ContactMessage` y envía notificación por correo al administrador (`SiteSettings.contact_email` o `DEFAULT_FROM_EMAIL`).

### Suscripción al Boletín
- Disponible en el footer global y en el bloque destacado del Home.
- Procesamiento mediante petición estándar o `fetch`/HTMX para mostrar confirmación sin recargar toda la página: *"¡Gracias por suscribirte! Revisa tu bandeja pronto."*
- Validación de correo duplicado con mensaje amable (*"Este correo ya forma parte de nuestra comunidad"*).
