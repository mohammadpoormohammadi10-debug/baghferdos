from django.urls import path
from . import views

urlpatterns = [
    path('', views.locations_list, name='locations_list'),
    path('tickets/', views.ticket_list, name='ticket_list'),
    path('map/', views.location_map, name='location_map'),
    path('map/download/jpg/', views.download_map_jpg, name='download_map_jpg'),
    path('map/download/pdf/', views.download_map_pdf, name='download_map_pdf'),
    path('<int:pk>/', views.location_detail, name='location_detail'),
]