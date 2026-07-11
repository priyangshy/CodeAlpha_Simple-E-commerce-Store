from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.views.decorators.http import require_POST
from .models import Product, Order, OrderItem
from django.contrib import messages


def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'product_detail.html', {'product': product})


def _get_cart(request):
    return request.session.setdefault('cart', {})


@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = _get_cart(request)
    qty = int(request.POST.get('quantity', 1))
    cart_item = cart.get(str(product.id), {'quantity': 0, 'price': str(product.price)})
    cart_item['quantity'] = cart_item.get('quantity', 0) + qty
    cart[str(product.id)] = cart_item
    request.session['cart'] = cart
    messages.success(request, f'Added {product.name} to cart.')
    return redirect('cart')


def cart_view(request):
    cart = _get_cart(request)
    items = []
    total = 0
    for pid, data in cart.items():
        try:
            product = Product.objects.get(id=pid)
        except Product.DoesNotExist:
            continue
        quantity = data.get('quantity', 0)
        price = product.price
        subtotal = price * quantity
        total += subtotal
        items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})
    return render(request, 'cart.html', {'items': items, 'total': total})


@require_POST
def update_cart(request):
    cart = _get_cart(request)
    for key, value in request.POST.items():
        if key.startswith('qty_'):
            pid = key.split('_', 1)[1]
            try:
                qty = int(value)
            except ValueError:
                qty = 0
            if qty <= 0:
                cart.pop(pid, None)
            else:
                if pid in cart:
                    cart[pid]['quantity'] = qty
    request.session['cart'] = cart
    return redirect('cart')


def checkout(request):
    cart = _get_cart(request)
    if not cart:
        messages.info(request, 'Cart is empty.')
        return redirect('product_list')
    if request.method == 'POST':
        order = Order.objects.create(user=request.user if request.user.is_authenticated else None)
        for pid, data in cart.items():
            try:
                product = Product.objects.get(id=pid)
            except Product.DoesNotExist:
                continue
            quantity = data.get('quantity', 0)
            OrderItem.objects.create(order=order, product=product, quantity=quantity, price=product.price)
        order.paid = True
        order.save()
        request.session['cart'] = {}
        messages.success(request, 'Order placed successfully.')
        return redirect('product_list')
    # GET
    items = []
    total = 0
    for pid, data in cart.items():
        try:
            product = Product.objects.get(id=pid)
        except Product.DoesNotExist:
            continue
        quantity = data.get('quantity', 0)
        subtotal = product.price * quantity
        total += subtotal
        items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})
    return render(request, 'checkout.html', {'items': items, 'total': total})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('product_list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})
