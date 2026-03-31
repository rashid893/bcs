from django.views.generic import ListView, DetailView
from django.shortcuts import get_object_or_404
from .models import CultureArticle, CultureCategory

class CultureListView(ListView):
    model               = CultureArticle
    template_name       = 'culture/index.html'
    context_object_name = 'articles'
    paginate_by         = 9

    def get_queryset(self):
        qs  = CultureArticle.objects.select_related('category')
        cat = self.request.GET.get('category', '')
        if cat: qs = qs.filter(category__slug=cat)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['categories'] = CultureCategory.objects.all()
        ctx['active_cat'] = self.request.GET.get('category', '')
        return ctx

class CultureDetailView(DetailView):
    model               = CultureArticle
    template_name       = 'culture/detail.html'
    context_object_name = 'article'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['related'] = CultureArticle.objects.filter(
            category=self.object.category).exclude(pk=self.object.pk)[:3]
        return ctx
