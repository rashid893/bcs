from django.views.generic import ListView, DetailView
from .models import Story, Proverb, StoryCategory

class StoryListView(ListView):
    model               = Story
    template_name       = 'stories/index.html'
    context_object_name = 'stories'
    paginate_by         = 9

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['categories'] = StoryCategory.objects.all()
        return ctx

class StoryDetailView(DetailView):
    model               = Story
    template_name       = 'stories/detail.html'
    context_object_name = 'story'

class ProverbListView(ListView):
    model               = Proverb
    template_name       = 'stories/proverbs.html'
    context_object_name = 'proverbs'
    paginate_by         = 20

class ProverbDetailView(DetailView):
    model               = Proverb
    template_name       = 'stories/proverb_detail.html'
    context_object_name = 'proverb'
