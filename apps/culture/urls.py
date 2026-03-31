from django.urls import path
from . import views

app_name = 'culture'

urlpatterns = [
    path('',             views.CultureListView.as_view(),  name='index'),
    path('<slug:slug>/', views.CultureDetailView.as_view(),name='detail'),
]
