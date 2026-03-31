"""apps/dictionary/urls.py"""

from django.urls import path
from . import views

app_name = 'dictionary'

urlpatterns = [
    path('',                        views.DictionaryIndexView.as_view(),    name='index'),
    path('search/',                 views.DictionarySearchView.as_view(),   name='search'),
    path('alphabetical/',           views.AlphabeticalView.as_view(),       name='alphabetical'),
    path('word-of-the-day/',        views.WordOfDayView.as_view(),          name='word_of_day'),
    path('alphabet-guide/',         views.AlphabetGuideView.as_view(),      name='alphabet'),
    path('phrases/',                views.PhrasesView.as_view(),            name='phrases'),
    path('suggest/',                views.ajax_suggest,                     name='suggest'),
    path('category/<slug:slug>/',   views.DictionaryCategoryView.as_view(), name='category'),
    path('<slug:slug>/',            views.DictionaryWordDetailView.as_view(),name='word_detail'),
]
