def cart_count(request):
    cart = request.session.get('cart', {})
    count = 0
    try:
        for v in cart.values():
            count += int(v.get('quantity', 0))
    except Exception:
        count = 0
    return {'cart_count': count}
