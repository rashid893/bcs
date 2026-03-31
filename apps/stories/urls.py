from django.urls import path
from . import views

app_name = 'stories'

urlpatterns = [
    path('',                   views.StoryListView.as_view(),    name='index'),
    path('proverbs/',          views.ProverbListView.as_view(),  name='proverbs'),
    path('proverbs/<slug:slug>/', views.ProverbDetailView.as_view(), name='proverb_detail'),
    path('<slug:slug>/',       views.StoryDetailView.as_view(),  name='detail'),
]
