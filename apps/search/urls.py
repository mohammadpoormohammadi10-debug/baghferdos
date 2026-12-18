from django.urls import path
import apps.search.views as views


urlpatterns = [
    path('',views.search_results,name="search_results"),
]