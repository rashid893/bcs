from django.views.generic import FormView, ListView
from django.urls import reverse_lazy
from django.contrib import messages
from django.utils.translation import gettext_lazy as _
from .forms import ContactForm
from .models import FAQ

class ContactView(FormView):
    template_name = 'contact/index.html'
    form_class    = ContactForm
    success_url   = reverse_lazy('contact:index')

    def form_valid(self, form):
        form.save()
        messages.success(self.request, _('Thank you! Your message has been sent.'))
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['faqs'] = FAQ.objects.filter(is_active=True)
        return ctx
