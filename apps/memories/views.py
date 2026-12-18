from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Memory
from .forms import MemoryForm


def index(request):
    memories = Memory.objects.filter(Status=True).select_related('User_Code').order_by('-Date_of_Entry')
    return render(request, 'memories/memory_list.html', {'memories': memories})


@login_required(login_url='/user/login/')
def create_memory(request):
    if request.method == 'POST':
        form = MemoryForm(request.POST, request.FILES)
        if form.is_valid():
            memory = form.save(commit=False)
            memory.User_Code = request.user
            memory.Status = False
            memory.save()
            messages.success(request, 'خاطره شما ثبت شد و پس از تایید مدیر در سایت نمایش داده می‌شود.')
            return redirect('memory_list')
        else:
            messages.error(request, 'لطفاً خطاهای فرم را بررسی کنید.')
    else:
        form = MemoryForm()
    return render(request, 'memories/memory_form.html', {'form': form})