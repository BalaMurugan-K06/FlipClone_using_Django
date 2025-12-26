from django.shortcuts import render
from products.models import Product, Category

def home(request):
    featured_products = Product.objects.filter(is_featured=True)

    return render(request, 'home.html', {
        'featured_products': featured_products
    })