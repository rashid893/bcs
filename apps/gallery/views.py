from django.views.generic import ListView
from django.shortcuts import get_object_or_404
from .models import GalleryItem, GalleryCategory

class GalleryListView(ListView):
    model               = GalleryItem
    template_name       = 'gallery/index.html'
    context_object_name = 'items'
    paginate_by         = 24

    def get_queryset(self):
        qs  = GalleryItem.objects.select_related('category')
        cat = self.request.GET.get('category', '')
        if cat: qs = qs.filter(category__slug=cat)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['categories'] = GalleryCategory.objects.all()
        ctx['active_cat'] = self.request.GET.get('category', '')
        return ctx
