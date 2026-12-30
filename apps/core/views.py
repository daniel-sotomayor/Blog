from django.views.generic import TemplateView

from apps.blog.models import Category, Post, Quote


class HomeView(TemplateView):
    """Página principal con frases destacadas y últimos artículos."""

    template_name = "core/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        featured_quotes = Quote.objects.filter(is_published=True, is_featured=True)[:5]
        if not featured_quotes:
            featured_quotes = Quote.objects.filter(is_published=True)[:5]

        latest_posts = (
            Post.published.select_related("author", "category")
            .prefetch_related("tags")[:6]
        )
        featured_post = (
            Post.published.select_related("author", "category")
            .filter(is_featured=True)
            .first()
        )

        context.update({
            "featured_quotes": featured_quotes,
            "featured_post": featured_post,
            "latest_posts": latest_posts,
            "categories": Category.objects.filter(is_active=True)[:6],
        })
        return context


class AboutView(TemplateView):
    """Página institucional 'Acerca de'."""

    template_name = "core/about.html"


class PrivacyPolicyView(TemplateView):
    """Política de Privacidad y Protección de Datos."""

    template_name = "core/legal_privacy.html"


class CookiePolicyView(TemplateView):
    """Política de Cookies."""

    template_name = "core/legal_cookies.html"


class LegalNoticeView(TemplateView):
    """Aviso Legal, Propiedad Intelectual y Exención de Responsabilidad."""

    template_name = "core/legal_notice.html"
