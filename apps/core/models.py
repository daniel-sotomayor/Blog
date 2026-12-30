from django.db import models
from django_ckeditor_5.fields import CKEditor5Field


class SiteSettings(models.Model):
    """Configuración general del sitio (patrón Singleton)."""

    site_name = models.CharField(
        max_length=100,
        default="Reflexiones & Motivación",
        verbose_name="Nombre del sitio",
    )
    tagline = models.CharField(
        max_length=200,
        default="Ideas, reflexiones y mensajes diarios para impulsar tu mejor versión.",
        blank=True,
        verbose_name="Lema o subtítulo",
    )
    about_text = CKEditor5Field(
        "Texto 'Acerca de'",
        config_name="extends",
        blank=True,
    )
    hero_image = models.ImageField(
        upload_to="site/",
        blank=True,
        null=True,
        verbose_name="Imagen principal (opcional)",
    )
    contact_email = models.EmailField(
        blank=True,
        verbose_name="Correo de contacto público / notificaciones",
    )
    instagram_url = models.URLField(blank=True, verbose_name="Instagram URL")
    facebook_url = models.URLField(blank=True, verbose_name="Facebook URL")
    x_url = models.URLField(blank=True, verbose_name="X (Twitter) URL")

    class Meta:
        verbose_name = "Configuración del sitio"
        verbose_name_plural = "Configuración del sitio"

    def __str__(self):
        return self.site_name

    def save(self, *args, **kwargs):
        # Garantiza una única fila de configuración (Singleton)
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj
