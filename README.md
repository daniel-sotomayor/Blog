# Blog de Reflexiones, Ideas y Motivación (Django)

Plataforma web moderna, responsive y autoadministrable construida con **Python & Django**, diseñada para publicar y difundir reflexiones, artículos y frases motivacionales.

## Características Principales

- **CMS Intuitivo (`Django Admin` + `Unfold` + `CKEditor 5`):** Publicación de artículos, frases, categorías, etiquetas e imágenes sin conocimientos técnicos.
- **Vista Previa antes de Publicar:** Los editores pueden previsualizar borradores en tiempo real con el diseño final antes de hacerlos públicos.
- **Diseño Responsive + Animaciones 2D/3D:** Interfaz editorial adaptable a móviles, tablets y escritorio con transiciones suaves y tarjetas interactivas.
- **Difusión Social y SEO:** Botones de compartir en WhatsApp, X, Facebook, LinkedIn y copiar enlace, con soporte **Open Graph**, **Twitter Cards** y `sitemap.xml`.
- **Contacto y Boletín:** Formulario de contacto con protección *honeypot* y suscripción a boletín por correo con baja en un clic.
- **Cumplimiento Legal:** Banner de consentimiento de cookies, Política de Privacidad, Política de Cookies y Aviso Legal / Exención de responsabilidad.

---

## Credenciales de Acceso al Demo

Al ejecutar las migraciones iniciales (`python manage.py migrate`), el sistema crea automáticamente dos usuarios y contenido de muestra (categorías, etiquetas, artículos y frases):

| Rol | Usuario | Contraseña | Acceso |
| :--- | :--- | :--- | :--- |
| **Editor Demo** *(recomendado para probar)* | `demo_editor` | `Demo2026!` | Gestión de artículos, frases, categorías, etiquetas y vista previa en `/admin/` |
| **Administrador Principal** | `DTSR-dev` | `dtsr-dev` | Control total del CMS, usuarios, mensajes, suscriptores y configuración |

> **Nota de seguridad:** Cambia estas contraseñas desde `/admin/` si vas a utilizar el proyecto en un entorno productivo real.

---

## Instalación Local Rápida

```powershell
python -m venv .venv
.\.venv\Scripts\pip.exe install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

- Sitio público: `http://127.0.0.1:8000/`
- Panel CMS: `http://127.0.0.1:8000/admin/`

---

## Despliegue en Render

El proyecto incluye `render.yaml` (Blueprint) y `build.sh` listos para desplegar desde GitHub en **Render**. Consulta la guía paso a paso en [docs/05_guia_despliegue_render.md](docs/05_guia_despliegue_render.md).

## Documentación Completa

- [Índice de Documentación](docs/README.md)
- [Manual de Uso para Editores](docs/04_manual_usuario_editor.md)
- [Guía de Despliegue en Render](docs/05_guia_despliegue_render.md)
