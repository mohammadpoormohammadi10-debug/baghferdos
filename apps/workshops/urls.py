from django.urls import path
import apps.workshops.views as views


urlpatterns = [
    path('', views.index, name='workshop_list'),
]