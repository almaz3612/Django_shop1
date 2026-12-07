from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from .forms import *
from django.contrib import messages
from catalog.models import Product
# Create your views here.

@require_POST
def cart_add(request, product_id):
    product = get_object_or_404(Product,
                                pk=product_id,
                                is_active=True)

    cart = request.session.get('cart', {})
    product_key = str(product.pk)

    cart[product_key] = cart.get(product_key, 0) + 1
    ## словарный метод .get позволяет установить значение по умолчанию, при отсутствии такового, вторым аргументом.
    ## То есть если cart[product_key] не 0, то второй аргумент просто не используется и будет работать как cart[product_key] = cart.get(product_key) + 1
    request.session['cart'] = cart
    source = request.POST.get('source')

    if source == 'catalog':
        return redirect('product_list')

    return redirect('product_detail', slug=product.slug)

def cart_detail(request):
    cart = request.session.get('cart', {})
    print('Корзина в сессии:', cart)

    products = Product.objects.filter(
        pk__in=cart.keys(),
        ## "__in" то что входит в ключи cart. Ещё спрошу про keys.
        is_active=True
    )

    items = []
    total = 0

    for product in products:
        quantity = cart[str(product.pk)]
        subtotal = product.price * quantity

        items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })
        total += subtotal

    return render(
        request,
        'cart/cart_detail.html',
        {'items': items, 'total': total}
    )

@require_POST
def cart_remove(request, product_id):
    cart = request.session.get('cart', {})
    product_key = str(product_id)

    if product_key in cart:
        del cart[product_key]

    request.session['cart'] = cart
    source = request.POST.get('source')

    if source == 'catalog':
        return redirect('product_list')

    return redirect('cart_detail')

@require_POST
def cart_update(request, product_id):
    product = get_object_or_404(Product,pk=product_id,is_active=True)
    cart = request.session.get('cart', {})
    product_key = str(product_id)

    if product_key not in cart:
        return redirect('cart_detail')

    form = CartQuantityForm(request.POST)

    if form.is_valid():
        quantity = form.cleaned_data['quantity']
        action = request.POST.get('action', 'update')

        if action == 'increase':
            quantity += 1
        elif action == 'decrease':
            quantity -= 1

        if quantity < 1:
            messages.error(request, 'Минимальное количество — 1.')
        elif quantity > product.stock:
            messages.error(
                request,
                f'На складе доступно: {product.stock} шт.',
            )
        else:
            cart[product_key] = quantity
            request.session['cart'] = cart
    else:
        messages.error(request, 'Введите целое количество не меньше 1.')

    return redirect('cart_detail')