import uuid
from django.db import models


class NewsletterSubscriber(models.Model):
    """Suscriptor al boletín por correo electrónico."""

    email = models.EmailField(unique=True, verbose_name="Correo electrónico")
    name = models.CharField(max_length=100, blank=True, verbose_name="Nombre (opcional)")
    is_active = models.BooleanField(default=True, verbose_name="Suscripción activa")
    unsubscribe_token = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
    )
    subscribed_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de suscripción")

    class Meta:
        verbose_name = "Suscriptor al boletín"
        verbose_name_plural = "Suscriptores al boletín"
        ordering = ["-subscribed_at"]

    def __str__(self):
        return self.email


class ContactMessage(models.Model):
    """Mensaje enviado desde el formulario de contacto."""

    name = models.CharField(max_length=120, verbose_name="Nombre")
    email = models.EmailField(verbose_name="Correo electrónico")
    subject = models.CharField(max_length=180, verbose_name="Asunto")
    message = models.TextField(verbose_name="Mensaje")
    is_read = models.BooleanField(default=False, verbose_name="Leído")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Recibido el")

    class Meta:
        verbose_name = "Mensaje de contacto"
        verbose_name_plural = "Mensajes de contacto"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.subject} — {self.name}"
