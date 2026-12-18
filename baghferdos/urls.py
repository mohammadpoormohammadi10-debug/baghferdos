
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('apps.mainapp.urls')),
    path('article/',include('apps.article.urls')),
    path('gallery/',include('apps.gallery.urls')),
    path('locations/',include('apps.locations.urls')),
    path('memories/',include('apps.memories.urls')),
    path('search/',include('apps.search.urls')),
    path('user/',include('apps.user.urls')),
    path('workshops/',include('apps.workshops.urls'))
]


if settings.DEBUG:
    urlpatterns +=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)


admin.site.site_header='پنل مدیریت'
admin.site.index_title='به پنل مدیریت خوش امدید'