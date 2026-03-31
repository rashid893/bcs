from django.urls import path
from . import views

app_name = 'foods'

urlpatterns = [
    path('',                     views.FoodListView.as_view(),     name='index'),
    path('category/<slug:slug>/',views.FoodCategoryView.as_view(), name='category'),
    path('<slug:slug>/',         views.FoodDetailView.as_view(),   name='detail'),
]
