from django.views.generic import TemplateView

class AboutView(TemplateView):
    template_name = 'pages/about.html'

class PrivacyView(TemplateView):
    template_name = 'pages/privacy.html'

class TermsView(TemplateView):
    template_name = 'pages/terms.html'

class FAQPageView(TemplateView):
    template_name = 'pages/faq.html'

    def get_context_data(self, **kwargs):
        from apps.contact.models import FAQ
        ctx = super().get_context_data(**kwargs)
        ctx['faqs'] = FAQ.objects.filter(is_active=True)
        return ctx
