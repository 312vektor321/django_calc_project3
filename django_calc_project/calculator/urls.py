from django.urls import path
from . import views

urlpatterns = [
    path('', views.calculator_view, name='calculator_main'),
    path('calculate/', views.calculate, name='calculate'),
    path('history/', views.history_view, name='history'),
]