from decimal import Decimal
from catalog.models import Product


def cart_summary(request):
    cart = request.session.get('cart', {})

    products = Product.objects.filter(
        pk__in=cart.keys(),
        is_active=True,
    )

    quantity_total = 0
    price_total = Decimal('0.00')
    items = []
    quantities = {}
    for product in products:
        quantity = cart[str(product.pk)]
        quantities[product.pk] = quantity

        quantity_total += quantity
        price_total += product.price * quantity
        items.append({
            'product': product,
            'quantity': quantity,
        })

    return {
        'cart_quantity_total': quantity_total,
        'cart_price_total': price_total,
        'cart_widget_items': items,
        'cart_quantities': quantities,
    }
