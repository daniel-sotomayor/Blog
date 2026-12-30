# 05. Guía de Despliegue en Render y Subida a GitHub

Esta guía explica cómo subir el proyecto a GitHub (`https://github.com/daniel-sotomayor/Blog.git`) y desplegarlo como demo en **Render** usando `render.yaml` y `build.sh`.

---

## 1. Subir el proyecto a GitHub

Desde la raíz del proyecto, verifica los archivos y realiza el commit y push hacia `origin/main`:

```powershell
git add .
git commit -m "Proyecto Django Blog Motivacional listo para demo y Render"
git push -u origin main
```

---

## 2. Desplegar en Render (Blueprint automático)

El repositorio ya incluye:
- `render.yaml`: define el servicio web Python + la base de datos PostgreSQL gratuita + variables de entorno (`DJANGO_SETTINGS_MODULE=config.settings.production`, `SECRET_KEY`, `ALLOWED_HOSTS=.onrender.com`).
- `build.sh`: instala dependencias, ejecuta `collectstatic --no-input` y corre `migrate` (creando automáticamente las categorías, etiquetas, contenido demo y los usuarios `DTSR-dev` y `demo_editor`).

### Pasos en Render
1. Inicia sesión en [Render Dashboard](https://dashboard.render.com/).
2. Haz clic en **New +** → **Blueprint**.
3. Conecta tu cuenta de GitHub y selecciona el repositorio **`daniel-sotomayor/Blog`**.
4. Render detectará automáticamente `render.yaml`. Asigna un nombre al Blueprint (por ejemplo, `blog-motivacional-demo`) y haz clic en **Apply**.
5. Espera unos minutos a que finalice el build y el despliegue.
6. Al terminar, tu demo estará disponible en `https://<tu-servicio>.onrender.com/`.

---

## 3. Verificación Post-Despliegue

1. Abre `https://<tu-servicio>.onrender.com/` y comprueba que se muestran las frases destacadas, los artículos de muestra y el banner de cookies.
2. Ingresa a `https://<tu-servicio>.onrender.com/admin/` con las credenciales del demo:
   - **Editor Demo:** `demo_editor` / `Demo2026!`
   - **Admin Principal:** `DTSR-dev` / `dtsr-dev`
3. Prueba crear un borrador y usar el botón **"Previsualizar antes de publicar ↗"**.

> **Nota sobre archivos multimedia en el plan gratuito de Render:** El almacenamiento en disco de Render Free es efímero entre reinicios. Las imágenes de portada subidas en el demo funcionarán durante la sesión activa, pero si deseas persistencia permanente de imágenes en producción, conecta Cloudinary o AWS S3.
