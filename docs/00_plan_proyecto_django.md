# 00. Plan del Proyecto: Sitio Web de Reflexiones, Ideas y Motivación en Django

## 1. Visión y Objetivos del Proyecto

Crear una plataforma web moderna, atractiva, rápida y fácil de navegar para publicar y difundir **reflexiones, ideas y mensajes de motivación**, cumpliendo con todos los objetivos del cliente:

1. **Diseño atractivo, moderno y fácil de navegar:** Estética limpia, tipografía legible enfocada en la lectura, jerarquía visual clara y navegación intuitiva.
2. **Sistema de Gestión de Contenidos (CMS) intuitivo:** Basado en **Django Admin personalizado** (con tema moderno como `django-unfold` o `django-jazzmin` y editor enriquecido `django-ckeditor-5`), permitiendo publicar entradas de texto, frases e imágenes sin conocimientos técnicos.
3. **Diseño 100% adaptable (Responsive):** Experiencia óptima en computadoras de escritorio, tablets y teléfonos móviles.
4. **Sección de inicio de alto impacto:** Frase destacada del día / carrusel de frases motivacionales + cuadrícula de últimos artículos y reflexiones.
5. **Difusión en redes sociales:** Botones para compartir con un clic en WhatsApp, X (Twitter), Facebook, LinkedIn y copiar enlace, respaldados por etiquetas **Open Graph** y **Twitter Cards** para previsualizaciones atractivas.
6. **Captación y contacto:** Formulario de contacto básico con protección anti-spam y suscripción a boletín por correo (newsletter).
7. **Capacitación y autonomía:** Manual breve y visual de uso para que el equipo editorial cargue contenido de forma independiente.

---

## 2. Stack Tecnológico Recomendado

| Capa | Tecnología | Justificación |
| :--- | :--- | :--- |
| **Backend / Framework** | Python 3.12+ & Django 5.x | Framework robusto, seguro, con ORM maduro y panel administrativo integrado. |
| **Base de Datos** | PostgreSQL (Prod) / SQLite (Dev) | Confiable, estándar en producción (compatible con Render, Neon, Railway). |
| **Interfaz CMS (Admin)** | `django-unfold` (o `django-jazzmin`) + `django-ckeditor-5` | Convierte el admin nativo de Django en un CMS moderno, visual e intuitivo para redactores. |
| **Frontend & Estilos** | Django Templates + Tailwind CSS (o Bootstrap 5) | Renderizado en servidor (SSR) rápido, excelente para SEO y diseño responsive. |
| **Procesamiento de Imágenes** | `Pillow` + `django-imagekit` (opcional) | Validación, redimensionamiento y optimización automática de imágenes subidas. |
| **Archivos Estáticos / Media** | `WhiteNoise` (estáticos) + Cloudinary / S3 (media en prod) | Evita pérdida de imágenes subidas en contenedores efímeros (como Render). |
| **Envío de Correos** | SMTP / Resend / SendGrid (`django-anymail`) | Confirmación de contacto y futuras campañas del boletín. |
| **Despliegue** | Gunicorn + Uvicorn + Render / Railway | Despliegue continuo desde GitHub con `build.sh` y `render.yaml`. |

---

## 3. Arquitectura de Aplicaciones Django

El proyecto se organiza de forma modular en **4 aplicaciones Django** dentro de un proyecto principal (`config/`):

```text
blog_motivacional/
├── config/                 # Configuración global (settings, urls, wsgi/asgi)
└── apps/
    ├── core/               # Home, páginas estáticas (Acerca de), configuración del sitio y SEO global
    ├── blog/               # Artículos/reflexiones, categorías, etiquetas, frases motivacionales y búsqueda
    ├── engagement/         # Formulario de contacto y suscripción a boletín (newsletter)
    └── accounts/           # Perfil de autor/editor (extensión ligera de User para firma y bio)
```

---

## 4. Alcance Funcional (MVP vs. Fases Futuras)

### Fase 1: MVP (Alcance Principal)
- Página de inicio con **frase destacada** y **últimos artículos**.
- Listado de artículos con filtro por **categoría**, **etiqueta** y **buscador**.
- Vista de detalle de artículo con imagen de portada, tiempo estimado de lectura, autor, artículos relacionados y **botones de compartir en redes sociales**.
- Sección/galería de **frases motivacionales** (texto + autor + imagen opcional compartible).
- Formulario de **Contacto** (nombre, correo, asunto, mensaje) con almacenamiento en BD y notificación por email.
- Formulario de **Suscripción al Boletín** (correo electrónico, validación de duplicados, estado activo/baja).
- Panel CMS en Django Admin organizado en español, con vista previa y editor WYSIWYG.
- Manual de usuario para editores.

### Fase 2: Evolución Opcional (Post-lanzamiento)
- Envío automatizado de boletines semanales desde el panel admin o integración con Brevo/Mailchimp.
- Generador automático de tarjetas de imagen para frases (para compartir en Instagram/WhatsApp).
- Comentarios moderados o reacciones simples ("Me inspira").
- Modo oscuro/claro seleccionable por el usuario.

---

## 5. Plan de Trabajo y Cronograma Estimado

| Etapa | Actividades Clave | Entregable | Estimación |
| :--- | :--- | :--- | :--- |
| **1. Configuración Base** | Repositorio, entorno virtual, Django 5, estructura modular, PostgreSQL, Tailwind/Bootstrap. | Proyecto base corriendo localmente. | 2 días |
| **2. Modelos y CMS** | Modelos de `blog`, `core` y `engagement`; migraciones; personalización de Django Admin + CKEditor 5. | CMS funcional para cargar pruebas. | 3 días |
| **3. Frontend y UX/UI** | Templates base responsive, Home (frases + artículos), detalle de artículo, filtros, contacto y newsletter. | Sitio navegable en móvil y escritorio. | 4 días |
| **4. SEO, Redes y Seguridad** | Open Graph, botones de compartir, sitemap.xml, robots.txt, protección CSRF/honeypot anti-spam. | Sitio optimizado para difusión. | 2 días |
| **5. Pruebas y Despliegue** | Tests unitarios/integración, carga de contenido inicial, despliegue en Render/Cloud, entrega de manual. | Sitio en producción + Guía de uso. | 2 días |

*Total estimado para MVP completo: ~13 días hábiles (aprox. 2.5 a 3 semanas).*
