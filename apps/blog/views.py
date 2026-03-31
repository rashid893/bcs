from django.views.generic import ListView, DetailView
from django.shortcuts import get_object_or_404
from .models import BlogPost, BlogCategory

class BlogListView(ListView):
    model               = BlogPost
    template_name       = 'blog/index.html'
    context_object_name = 'posts'
    paginate_by         = 9

    def get_queryset(self):
        return BlogPost.objects.filter(status='published').select_related('author', 'category')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['categories'] = BlogCategory.objects.all()
        return ctx

class BlogDetailView(DetailView):
    model               = BlogPost
    template_name       = 'blog/detail.html'
    context_object_name = 'post'

    def get_queryset(self):
        return BlogPost.objects.filter(status='published')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['related'] = BlogPost.objects.filter(
            status='published', category=self.object.category
        ).exclude(pk=self.object.pk)[:3]
        return ctx

class BlogCategoryView(ListView):
    model               = BlogPost
    template_name       = 'blog/index.html'
    context_object_name = 'posts'
    paginate_by         = 9

    def get_queryset(self):
        self.category = get_object_or_404(BlogCategory, slug=self.kwargs['slug'])
        return BlogPost.objects.filter(status='published', category=self.category)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['categories']   = BlogCategory.objects.all()
        ctx['active_cat']   = self.category
        return ctx
