from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import FormView

from apps.core.models import SiteSettings

from .forms import ContactForm, NewsletterForm
from .models import NewsletterSubscriber


class ContactView(FormView):
    """Gestiona el envío del formulario de contacto."""

    template_name = "engagement/contact.html"
    form_class = ContactForm
    success_url = reverse_lazy("engagement:contact")

    def form_valid(self, form):
        # Si el campo honeypot fue llenado por un bot, simulamos éxito sin guardar
        if form.cleaned_data.get("website"):
            messages.success(self.request, "¡Gracias! Tu mensaje ha sido enviado.")
            return super().form_valid(form)

        contact_msg = form.save()
        site_settings = SiteSettings.get_solo()
        recipient = site_settings.contact_email or settings.DEFAULT_FROM_EMAIL

        if recipient:
            try:
                send_mail(
                    subject=f"[Contacto Web] {contact_msg.subject}",
                    message=(
                        f"De: {contact_msg.name} <{contact_msg.email}>\n\n"
                        f"{contact_msg.message}"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[recipient],
                    fail_silently=True,
                )
            except Exception:
                pass

        messages.success(
            self.request,
            "¡Gracias por escribirnos! Hemos recibido tu mensaje y te responderemos pronto.",
        )
        return super().form_valid(form)


class NewsletterSubscribeView(View):
    """Suscribe un correo al boletín (soporta petición estándar y AJAX/fetch)."""

    def post(self, request):
        email = request.POST.get("email", "").strip().lower()
        name = request.POST.get("name", "").strip()
        is_ajax = request.headers.get("X-Requested-With") == "XMLHttpRequest"

        if not email:
            msg = "Por favor, ingresa un correo electrónico válido."
            if is_ajax:
                return JsonResponse({"ok": False, "message": msg}, status=400)
            messages.error(request, msg)
            return redirect(request.META.get("HTTP_REFERER", "/"))

        existing = NewsletterSubscriber.objects.filter(email=email).first()
        if existing:
            if not existing.is_active:
                existing.is_active = True
                if name:
                    existing.name = name
                existing.save(update_fields=["is_active", "name"])
                msg = "¡Bienvenido de vuelta! Tu suscripción al boletín ha sido reactivada."
            else:
                msg = "Este correo ya forma parte de nuestra comunidad."
            if is_ajax:
                return JsonResponse({"ok": True, "message": msg})
            messages.info(request, msg)
            return redirect(request.META.get("HTTP_REFERER", "/"))

        form = NewsletterForm({"email": email, "name": name})
        if form.is_valid():
            form.save()
            msg = "¡Gracias por suscribirte! Pronto recibirás nuestras reflexiones."
            if is_ajax:
                return JsonResponse({"ok": True, "message": msg})
            messages.success(request, msg)
        else:
            msg = "Por favor, verifica que el correo electrónico sea válido."
            if is_ajax:
                return JsonResponse({"ok": False, "message": msg}, status=400)
            messages.error(request, msg)

        return redirect(request.META.get("HTTP_REFERER", "/"))


def unsubscribe_view(request, token):
    """Permite darse de baja del boletín mediante token único."""
    subscriber = get_object_or_404(NewsletterSubscriber, unsubscribe_token=token)
    subscriber.is_active = False
    subscriber.save(update_fields=["is_active"])
    return render(request, "engagement/unsubscribe_done.html", {"subscriber": subscriber})
