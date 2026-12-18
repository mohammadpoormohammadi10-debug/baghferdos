def cart_summary(request):
    cart = request.session.get('cart', {})
    if isinstance(cart, dict) and ('workshops' in cart or 'tickets' in cart):
        workshops_count = len(cart.get('workshops', {}))
        tickets_count = sum(cart.get('tickets', {}).values())
        total = workshops_count + tickets_count
    else:
        total = len(cart) if isinstance(cart, dict) else 0
    return {'cart_count': total}