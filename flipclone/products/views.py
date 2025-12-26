from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q, Avg
from django.http import JsonResponse
from .models import Product, Category, Review, Wishlist, ProductNotification
from cart.forms import CartAddProductForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def home_view(request):
    featured_products = Product.objects.filter(available=True)[:8]
    discounted_products = Product.objects.filter(
        discount_price__isnull=False, 
        available=True
    )[:8]
    categories = Category.objects.all()
    
    context = {
        'featured_products': featured_products,
        'discounted_products': discounted_products,
        'categories': categories,
    }
    return render(request, 'home.html', context)

def product_list(request, slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    
    if slug:
        category = get_object_or_404(Category, slug=slug)
        products = products.filter(category=category)
    
    # Search functionality
    query = request.GET.get('q')
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(brand__icontains=query)
        )
    
    # Sorting
    sort_by = request.GET.get('sort', 'name')
    if sort_by == 'price_low':
        products = products.order_by('price')
    elif sort_by == 'price_high':
        products = products.order_by('-price')
    elif sort_by == 'newest':
        products = products.order_by('-created')
    elif sort_by == 'discount':
        products = products.filter(discount_price__isnull=False).order_by('-discount_price')
    
    # Pagination
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'category': category,
        'categories': categories,
        'page_obj': page_obj,
        'query': query,
        'sort_by': sort_by,
    }
    return render(request, 'products/product_list.html', context)

def product_detail(request, id, slug):
    product = get_object_or_404(Product, id=id, slug=slug, available=True)
    cart_product_form = CartAddProductForm()
    
    # Get average rating
    average_rating = Review.objects.filter(product=product).aggregate(Avg('rating'))['rating__avg']

    reviews = product.reviews.all()
    
    # Related products
    related_products = Product.objects.filter(category=product.category, available=True).exclude(id=product.id)[:4]

    context = {
        'product': product,
        'cart_product_form': cart_product_form,
        'average_rating': average_rating,
        'reviews': reviews,
        'related_products': related_products
    }
    
    return render(request, 'products/product_detail.html', context)


@login_required
def add_review(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')

        Review.objects.create(
            user=request.user,
            product=product,
            rating=rating,
            comment=comment
        )

        messages.success(request, "Review added successfully")

    return redirect('products:product_detail', product_id=product.id)


@login_required
def add_to_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    wishlist, created = Wishlist.objects.get_or_create(user=request.user)
    
    if product in wishlist.products.all():
        message = "Product already in wishlist"
    else:
        wishlist.products.add(product)
        message = "Added to wishlist"
        
    if request.headers.get('x-requested-with') == 'XMLHttpRequest' or 'application/json' in request.META.get('HTTP_ACCEPT', ''):
        return JsonResponse({'success': True, 'message': message})
        
    messages.info(request, message)
    return redirect('products:product_detail', id=product.id, slug=product.slug)


def add_notification(request):
    if request.method == 'POST':
        import json
        data = json.loads(request.body)
        email = data.get('email')
        product_id = data.get('product_id')
        
        if email and product_id:
            try:
                product = Product.objects.get(id=product_id)
                ProductNotification.objects.get_or_create(email=email, product=product)
                return JsonResponse({'success': True, 'message': 'We will notify you when available'})
            except Product.DoesNotExist:
                return JsonResponse({'success': False, 'message': 'Product not found'}, status=404)
                
    return JsonResponse({'success': False, 'message': 'Invalid request'}, status=400)

def about(request):
    return render(request, 'about.html')

def contact(request):
    if request.method == 'POST':
        messages.success(request, "Thanks for contacting us! We will get back to you soon.")
        return redirect('products:contact')
    return render(request, 'contact.html')