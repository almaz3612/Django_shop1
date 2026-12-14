from django.shortcuts import render, get_object_or_404
from catalog.models import Product, Category


def product_list(request):
    products = Product.objects.filter(is_active=True).select_related("category")
    cart = request.session.get("cart", {})
    for product in products:
        product.cart_quantity = int(cart.get(str(product.pk), 0))
    categories = Category.objects.filter(product__is_active=True).distinct().order_by("name")
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()
    availability = request.GET.get("availability", "")
    sort = request.GET.get("sort", "")
    if query:
        products = products.filter(name__icontains=query)
    if category.isdigit():
        products = products.filter(category_id=category)
    if availability == "in_stock":
        products = products.filter(stock__gt=0)
    elif availability == "out_of_stock":
        products = products.filter(stock=0)
    if sort == "price_asc": products = products.order_by("price", "name")
    elif sort == "price_desc": products = products.order_by("-price", "name")
    elif sort == "name": products = products.order_by("name")
    return render(request, "catalog/product_list.html", {"products": products, "categories": categories, "query": query, "selected_category": category, "availability": availability, "sort": sort})


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    product.cart_quantity = int(request.session.get("cart", {}).get(str(product.pk), 0))
    return render(request, "catalog/product_detail.html", {"product": product})
