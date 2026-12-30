from django.urls import path

from .views import AboutView, CookiePolicyView, HomeView, LegalNoticeView, PrivacyPolicyView

app_name = "core"

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("acerca-de/", AboutView.as_view(), name="about"),
    path("politica-de-privacidad/", PrivacyPolicyView.as_view(), name="privacy"),
    path("politica-de-cookies/", CookiePolicyView.as_view(), name="cookies"),
    path("aviso-legal/", LegalNoticeView.as_view(), name="legal"),
]
