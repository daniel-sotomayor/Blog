import csv
from django.contrib import admin
from django.http import HttpResponse
from unfold.admin import ModelAdmin

from .models import ContactMessage, NewsletterSubscriber


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(ModelAdmin):
    list_display = ("email", "name", "is_active", "subscribed_at")
    list_filter = ("is_active", "subscribed_at")
    search_fields = ("email", "name")
    readonly_fields = ("unsubscribe_token", "subscribed_at")
    actions = ["export_active_csv"]

    @admin.action(description="Exportar suscriptores activos a CSV")
    def export_active_csv(self, request, queryset):
        response = HttpResponse(content_type="text/csv; charset=utf-8")
        response["Content-Disposition"] = 'attachment; filename="suscriptores_boletin.csv"'
        writer = csv.writer(response)
        writer.writerow(["Correo", "Nombre", "Activo", "Fecha de suscripción"])
        for sub in queryset.filter(is_active=True):
            writer.writerow([sub.email, sub.name, "Sí", sub.subscribed_at.strftime("%Y-%m-%d %H:%M")])
        return response


@admin.register(ContactMessage)
class ContactMessageAdmin(ModelAdmin):
    list_display = ("subject", "name", "email", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
    actions = ["mark_as_read"]

    @admin.action(description="Marcar mensajes seleccionados como leídos")
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
