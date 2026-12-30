from django import forms

from .models import ContactMessage, NewsletterSubscriber


class ContactForm(forms.ModelForm):
    """Formulario de contacto con protección honeypot anti-spam."""

    website = forms.CharField(
        required=False,
        widget=forms.HiddenInput,
        label="Sitio web",
    )
    accept_privacy = forms.BooleanField(
        required=True,
        label="Acepto la Política de Privacidad",
        error_messages={"required": "Debes aceptar la Política de Privacidad para enviar el mensaje."},
    )

    class Meta:
        model = ContactMessage
        fields = ("name", "email", "subject", "message")
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Tu nombre completo"}),
            "email": forms.EmailInput(attrs={"placeholder": "tu@correo.com"}),
            "subject": forms.TextInput(attrs={"placeholder": "¿Sobre qué nos escribes?"}),
            "message": forms.Textarea(attrs={"rows": 5, "placeholder": "Escribe tu mensaje o reflexión..."}),
        }


class NewsletterForm(forms.ModelForm):
    """Formulario de suscripción rápida al boletín."""

    class Meta:
        model = NewsletterSubscriber
        fields = ("email", "name")
        widgets = {
            "email": forms.EmailInput(attrs={"placeholder": "Tu correo electrónico", "required": True}),
            "name": forms.TextInput(attrs={"placeholder": "Tu nombre (opcional)"}),
        }
