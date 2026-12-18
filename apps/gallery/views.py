from django.shortcuts import render
from .models import Locations_Image_Gallery


def index(request):
    images = Locations_Image_Gallery.objects.select_related('Location_Code').all().order_by('-Date_of_Photography')
    context = {
        'images': images,
    }
    return render(request, 'gallery/gallery_list.html', context)