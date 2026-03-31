"""apps/core/context_processors.py"""

from .models import SiteSettings


def site_settings(request):
    """Inject site settings into every template context."""
    try:
        settings = SiteSettings.objects.first()
    except Exception:
        settings = None
    return {'site_settings': settings}
