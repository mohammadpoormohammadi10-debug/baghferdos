from django.shortcuts import render
from django.template import context
from .models import Workshop

def index(request):
    workshops = Workshop.objects.select_related('Workshop_Status_Code').all().order_by('-Registration_Date')
    context = {
        'workshops': workshops,
    }
    return render(request, 'workshops/workshop_list.html', context)