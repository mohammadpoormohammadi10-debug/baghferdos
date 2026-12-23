import os
import io

from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader

from django.conf import settings
from django.shortcuts import render, get_object_or_404
from django.http import FileResponse, Http404

from .models import Location, Ticket, ParkMap
from apps.gallery.models import Locations_Image_Gallery



def locations_list(request):
    locations = Location.objects.all().order_by('Location_Code')
    return render(request, 'locations/location_list.html', {'locations': locations})


def location_detail(request, pk):
    location = get_object_or_404(Location, pk=pk)
    gallery_images = Locations_Image_Gallery.objects.filter(
        Location_Code=location
    ).order_by('Image_Gallery_Code')
    return render(request, 'locations/location_detail.html', {
        'location': location,
        'gallery_images': gallery_images
    })


def ticket_list(request):
    tickets = Ticket.objects.all().select_related('Location_Code', 'Visitor_Type_Code')
    return render(request, 'locations/ticket_list.html', {'tickets': tickets})



def _get_map_jpg_path():
    return os.path.join(settings.MEDIA_ROOT, 'maps', 'bagh_map.jpg')


def location_map(request):
    map_exists = os.path.exists(_get_map_jpg_path())
    return render(request, 'locations/map.html', {'map_exists': map_exists})


def download_map_jpg(request):
    path = _get_map_jpg_path()
    if not os.path.exists(path):
        raise Http404('فایل نقشه JPG پیدا نشد.')

    return FileResponse(
        open(path, 'rb'),
        as_attachment=True,
        filename='bagh_map.jpg',
        content_type='image/jpeg'
    )


def download_map_pdf(request):
    path = _get_map_jpg_path()
    if not os.path.exists(path):
        raise Http404('فایل نقشه JPG پیدا نشد.')

    try:
        img = Image.open(path)
        if img.mode != 'RGB':
            img = img.convert('RGB')

        buffer = io.BytesIO()
        c = canvas.Canvas(buffer, pagesize=A4)
        page_w, page_h = A4
        iw, ih = img.size

        ratio = min(page_w / iw, page_h / ih)
        draw_w = iw * ratio
        draw_h = ih * ratio
        x = (page_w - draw_w) / 2
        y = (page_h - draw_h) / 2

        c.drawImage(ImageReader(img), x, y, width=draw_w, height=draw_h)
        c.showPage()
        c.save()
        buffer.seek(0)

        return FileResponse(
            buffer,
            as_attachment=True,
            filename='bagh_map.pdf',
            content_type='application/pdf'
        )
    except Exception:
        raise Http404('خطا در تبدیل نقشه به PDF.')