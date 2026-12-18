from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='memory_list'),
    path('create/', views.create_memory, name='create_memory'),
]