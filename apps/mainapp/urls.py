from django.urls import path
import apps.mainapp.views as views

urlpatterns = [
    path('', views.index, name='index'),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
    path('history/', views.history, name='history'),

    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:workshop_code>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:workshop_code>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/clear/', views.clear_cart, name='clear_cart'),
    path('cart/add-ticket/<int:ticket_code>/', views.add_ticket_to_cart, name='add_ticket_to_cart'),
    path('cart/remove-ticket/<int:ticket_code>/', views.remove_ticket_from_cart, name='remove_ticket_from_cart'),
]