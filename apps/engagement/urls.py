from django.urls import path

from .views import ContactView, NewsletterSubscribeView, unsubscribe_view

app_name = "engagement"

urlpatterns = [
    path("contacto/", ContactView.as_view(), name="contact"),
    path("boletin/suscribir/", NewsletterSubscribeView.as_view(), name="subscribe"),
    path("boletin/baja/<uuid:token>/", unsubscribe_view, name="unsubscribe"),
]
