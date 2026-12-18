from django.urls import path
import apps.article.views as views

urlpatterns = [
    path('', views.index, name='article_list'),
    path('category/<int:pk>/', views.article_category, name='article_category'),
    path('<int:pk>/', views.article_detail, name='article_detail'),
]