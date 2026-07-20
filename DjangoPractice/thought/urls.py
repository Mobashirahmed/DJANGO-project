from django.urls import path
from . import views

urlpatterns = [
    # path('', views.index, name='index'),
    path('', views.thought_list, name='thought_list'),
    path('add/', views.thought_add, name='thought_add'),
]