from django.urls import path
from . import views

urlpatterns = [
    path('', views.coffee_menu, name='coffee_menu'),
]