from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from apps.workshops.models import Workshop
from apps.locations.models import Ticket
from .forms import ContactForm
from .models import Message, GardenHistory



def index(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "پیغام شما با موفقیت ثبت شد و برای مدیر ارسال گردید.")
            return redirect('/')
        else:
            messages.error(request, "لطفاً خطاهای فرم را بررسی کنید.")
    else:
        form = ContactForm()

    return render(request, 'mainapp/index.html', {'contact_form': form})


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "پیغام شما با موفقیت ثبت شد. به زودی پاسخ داده می‌شود.")
            return redirect('contact')
        else:
            messages.error(request, "لطفاً خطاهای فرم را بررسی کنید.")
    else:
        form = ContactForm()

    return render(request, 'mainapp/contact.html', {'contact_form': form})


def about(request):
    return render(request, 'mainapp/about.html')


def history(request):
    histories = GardenHistory.objects.filter(Is_Active=True)
    return render(request, 'mainapp/history.html', {'histories': histories})



def _get_cart(request):
    cart = request.session.get('cart', {})
    if not isinstance(cart, dict) or ('workshops' not in cart and 'tickets' not in cart):
        cart = {'workshops': {}, 'tickets': {}}
    cart.setdefault('workshops', {})
    cart.setdefault('tickets', {})
    return cart


def _save_cart(request, cart):
    request.session['cart'] = cart
    request.session.modified = True



def add_to_cart(request, workshop_code):
    workshop = get_object_or_404(Workshop, Workshop_Code=workshop_code)
    cart = _get_cart(request)
    cart['workshops'][str(workshop_code)] = 1
    _save_cart(request, cart)
    messages.success(request, f"کارگاه «{workshop.Workshop_Title}» به سبد ثبت‌نام اضافه شد.")
    return redirect(request.META.get('HTTP_REFERER', 'workshop_list'))


def remove_from_cart(request, workshop_code):
    cart = _get_cart(request)
    cart['workshops'].pop(str(workshop_code), None)
    _save_cart(request, cart)
    return redirect('cart_detail')



def add_ticket_to_cart(request, ticket_code):
    ticket = get_object_or_404(Ticket, Ticket_Code=ticket_code)
    cart = _get_cart(request)
    key = str(ticket_code)

    qty = 1
    if request.method == 'POST':
        try:
            qty = max(1, int(request.POST.get('quantity', 1)))
        except (ValueError, TypeError):
            qty = 1

    cart['tickets'][key] = cart['tickets'].get(key, 0) + qty
    _save_cart(request, cart)
    messages.success(
        request,
        f"{qty} بلیط «{ticket.Visitor_Type_Code.get_code_display()}» برای {ticket.Location_Code.Location_Title} به سبد اضافه شد."  #type: ignore
    )
    return redirect(request.META.get('HTTP_REFERER', 'ticket_list'))


def remove_ticket_from_cart(request, ticket_code):
    cart = _get_cart(request)
    cart['tickets'].pop(str(ticket_code), None)
    _save_cart(request, cart)
    return redirect('cart_detail')



def cart_detail(request):
    cart = _get_cart(request)
    workshops = []
    tickets = []
    tickets_total_price = 0

    for code in cart['workshops'].keys():
        w = Workshop.objects.filter(
            Workshop_Code=int(code)
        ).select_related('Workshop_Status_Code').first()
        if w:
            workshops.append(w)

    for code, qty in cart['tickets'].items():
        t = Ticket.objects.filter(
            Ticket_Code=int(code)
        ).select_related('Location_Code', 'Visitor_Type_Code').first()
        if t:
            subtotal = t.Price_per_Person * qty
            tickets_total_price += subtotal
            tickets.append({
                'ticket': t,
                'quantity': qty,
                'subtotal': subtotal,
            })

    return render(request, 'mainapp/cart.html', {
        'workshops': workshops,
        'tickets': tickets,
        'tickets_total_price': tickets_total_price,
    })


def clear_cart(request):
    _save_cart(request, {'workshops': {}, 'tickets': {}})
    return redirect('cart_detail')