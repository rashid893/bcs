"""apps/core/urls.py"""

from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('',                    views.HomeView.as_view(),               name='home'),
    path('search/',             views.SearchView.as_view(),             name='search'),
    path('newsletter/subscribe/',views.NewsletterSubscribeView.as_view(),name='newsletter_subscribe'),
]
