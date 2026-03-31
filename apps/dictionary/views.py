"""apps/dictionary/views.py"""

from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView, DetailView, TemplateView
from django.http import JsonResponse
from django.db.models import Q

from .models import DictionaryWord, DictionaryCategory


class DictionaryIndexView(ListView):
    model = DictionaryWord
    template_name = 'dictionary/index.html'
    context_object_name = 'words'
    paginate_by = 30

    def get_queryset(self):
        qs = DictionaryWord.objects.select_related('category')
        q  = self.request.GET.get('q', '').strip()
        cat= self.request.GET.get('category', '').strip()
        letter = self.request.GET.get('letter', '').strip()

        if q:
            qs = qs.filter(
                Q(word__icontains=q) |
                Q(meaning_english__icontains=q) |
                Q(meaning_urdu__icontains=q)
            )
        if cat:
            qs = qs.filter(category__slug=cat)
        if letter:
            qs = qs.filter(word__istartswith=letter)

        return qs.order_by('word')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['categories']  = DictionaryCategory.objects.all()
        ctx['query']       = self.request.GET.get('q', '')
        ctx['active_cat']  = self.request.GET.get('category', '')
        ctx['active_letter']= self.request.GET.get('letter', '')
        ctx['alphabet']    = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        return ctx


class DictionarySearchView(DictionaryIndexView):
    template_name = 'dictionary/search.html'


class DictionaryWordDetailView(DetailView):
    model = DictionaryWord
    template_name = 'dictionary/word_detail.html'
    context_object_name = 'word'

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        # Increment view count
        DictionaryWord.objects.filter(pk=obj.pk).update(view_count=obj.view_count + 1)
        return obj

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        word = self.object
        ctx['related_words'] = DictionaryWord.objects.filter(
            category=word.category
        ).exclude(pk=word.pk)[:6]
        return ctx


class DictionaryCategoryView(ListView):
    model = DictionaryWord
    template_name = 'dictionary/category.html'
    context_object_name = 'words'
    paginate_by = 30

    def get_queryset(self):
        self.category = get_object_or_404(DictionaryCategory, slug=self.kwargs['slug'])
        return DictionaryWord.objects.filter(category=self.category).order_by('word')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['category']   = self.category
        ctx['categories'] = DictionaryCategory.objects.all()
        return ctx


class AlphabeticalView(ListView):
    model = DictionaryWord
    template_name = 'dictionary/alphabetical.html'
    context_object_name = 'words'
    paginate_by = 50

    def get_queryset(self):
        return DictionaryWord.objects.order_by('word').select_related('category')


class WordOfDayView(TemplateView):
    template_name = 'dictionary/word_of_day.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['word'] = DictionaryWord.get_word_of_day()
        return ctx


class AlphabetGuideView(TemplateView):
    template_name = 'dictionary/alphabet_guide.html'


class PhrasesView(ListView):
    template_name = 'dictionary/phrases.html'
    context_object_name = 'phrases'

    def get_queryset(self):
        # Import here to avoid circular import issues
        from apps.dictionary.models import DictionaryWord
        return DictionaryWord.objects.filter(part_of_speech='phrase').order_by('word')


def ajax_suggest(request):
    """AJAX endpoint: returns JSON word suggestions."""
    q = request.GET.get('q', '').strip()
    if len(q) < 2:
        return JsonResponse({'results': []})
    words = DictionaryWord.objects.filter(
        Q(word__icontains=q) | Q(meaning_english__icontains=q)
    ).values('word', 'meaning_english', 'slug')[:8]
    results = [
        {'word': w['word'], 'meaning_english': w['meaning_english'],
         'url': f"/dictionary/{w['slug']}/"}
        for w in words
    ]
    return JsonResponse({'results': results})
