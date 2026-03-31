from django.views.generic import ListView, DetailView
from django.shortcuts import get_object_or_404
from .models import FoodItem, FoodCategory

class FoodListView(ListView):
    model               = FoodItem
    template_name       = 'foods/index.html'
    context_object_name = 'foods'
    paginate_by         = 12

    def get_queryset(self):
        qs  = FoodItem.objects.select_related('category')
        cat = self.request.GET.get('category', '')
        q   = self.request.GET.get('q', '')
        if cat: qs = qs.filter(category__slug=cat)
        if q:   qs = qs.filter(name_brahui__icontains=q) | qs.filter(name_english__icontains=q)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['categories'] = FoodCategory.objects.all()
        ctx['query']      = self.request.GET.get('q', '')
        ctx['active_cat'] = self.request.GET.get('category', '')
        return ctx

class FoodDetailView(DetailView):
    model               = FoodItem
    template_name       = 'foods/detail.html'
    context_object_name = 'food'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['related'] = FoodItem.objects.filter(
            category=self.object.category).exclude(pk=self.object.pk)[:4]
        return ctx

class FoodCategoryView(ListView):
    model               = FoodItem
    template_name       = 'foods/index.html'
    context_object_name = 'foods'
    paginate_by         = 12

    def get_queryset(self):
        self.category = get_object_or_404(FoodCategory, slug=self.kwargs['slug'])
        return FoodItem.objects.filter(category=self.category)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['categories']   = FoodCategory.objects.all()
        ctx['active_cat']   = self.kwargs['slug']
        ctx['category']     = self.category
        return ctx
