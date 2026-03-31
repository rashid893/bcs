from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views import View
from django.views.generic import TemplateView
from django.contrib import messages
from django.utils.translation import gettext_lazy as _
from django.db.models import Q

from .models import NewsletterSubscriber


def _safe_import(app, model):
    try:
        import importlib
        m = importlib.import_module(f'apps.{app}.models')
        return getattr(m, model)
    except Exception:
        return None


class HomeView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        DictionaryWord = _safe_import('dictionary', 'DictionaryWord')
        FoodItem       = _safe_import('foods',      'FoodItem')
        BlogPost       = _safe_import('blog',       'BlogPost')
        Proverb        = _safe_import('stories',    'Proverb')
        GalleryItem    = _safe_import('gallery',    'GalleryItem')
        Story          = _safe_import('stories',    'Story')

        ctx['word_of_day']    = DictionaryWord.get_word_of_day() if DictionaryWord else None
        ctx['featured_words'] = DictionaryWord.objects.filter(is_featured=True).select_related('category')[:8] if DictionaryWord else []
        ctx['featured_foods'] = FoodItem.objects.filter(is_featured=True)[:6] if FoodItem else []
        ctx['latest_posts']   = BlogPost.objects.filter(status='published').order_by('-published_at')[:3] if BlogPost else []
        ctx['featured_proverb'] = Proverb.objects.filter(is_featured=True).order_by('?').first() if Proverb else None

        ctx['stats'] = {
            'words'  : DictionaryWord.objects.count() if DictionaryWord else 0,
            'foods'  : FoodItem.objects.count() if FoodItem else 0,
            'stories': Story.objects.count() if Story else 0,
            'gallery': GalleryItem.objects.count() if GalleryItem else 0,
        }
        return ctx


class SearchView(View):
    template_name = 'search_results.html'

    def get(self, request):
        q   = request.GET.get('q', '').strip()
        ctx = {'query': q, 'results': {}}

        if q:
            DictionaryWord = _safe_import('dictionary', 'DictionaryWord')
            FoodItem       = _safe_import('foods',      'FoodItem')
            BlogPost       = _safe_import('blog',       'BlogPost')
            Story          = _safe_import('stories',    'Story')
            Proverb        = _safe_import('stories',    'Proverb')

            if DictionaryWord:
                ctx['results']['words'] = (
                    DictionaryWord.objects.filter(word__icontains=q) |
                    DictionaryWord.objects.filter(meaning_english__icontains=q) |
                    DictionaryWord.objects.filter(meaning_urdu__icontains=q)
                ).distinct()
            if FoodItem:
                ctx['results']['foods'] = (
                    FoodItem.objects.filter(name_brahui__icontains=q) |
                    FoodItem.objects.filter(name_english__icontains=q)
                ).distinct()
            if BlogPost:
                ctx['results']['posts'] = BlogPost.objects.filter(
                    status='published', title__icontains=q)
            if Story:
                ctx['results']['stories'] = Story.objects.filter(title__icontains=q)
            if Proverb:
                ctx['results']['proverbs'] = (
                    Proverb.objects.filter(brahui__icontains=q) |
                    Proverb.objects.filter(english__icontains=q)
                ).distinct()

        return render(request, self.template_name, ctx)


class NewsletterSubscribeView(View):
    def post(self, request):
        email   = request.POST.get('email', '').strip()
        is_ajax = request.headers.get('x-requested-with') == 'XMLHttpRequest'

        if email:
            _, created = NewsletterSubscriber.objects.get_or_create(email=email)
            msg     = _('Thank you for subscribing!') if created else _('You are already subscribed.')
            success = True
        else:
            msg     = _('Please enter a valid email.')
            success = False

        if is_ajax:
            return JsonResponse({'success': success, 'message': str(msg)})

        if success:
            messages.success(request, msg)
        else:
            messages.error(request, msg)
        return redirect(request.META.get('HTTP_REFERER', '/'))


def error_404(request, exception=None):
    return render(request, '404.html', status=404)

def error_500(request):
    return render(request, '500.html', status=500)
