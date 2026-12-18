from django.urls import path
import apps.gallery.views as views


urlpatterns = [
    path('',views.index,name="gallery_list"),
]