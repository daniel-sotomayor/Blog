from apps.blog.models import Category
from apps.engagement.forms import NewsletterForm

from .models import SiteSettings


def site_context(request):
    """Inyecta configuración global, categorías activas y formulario de newsletter."""
    return {
        "site_settings": SiteSettings.get_solo(),
        "nav_categories": Category.objects.filter(is_active=True),
        "newsletter_form": NewsletterForm(),
    }
