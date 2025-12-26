from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from cart.cart import Cart
from .models import Order, OrderItem, ShippingAddress
from .forms import OrderCreateForm
import uuid

@login_required
def order_create(request):
    cart = Cart(request)
    
    if not cart:
        messages.warning(request, "Your cart is empty")
        return redirect('cart:cart_detail')
    
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.order_id = str(uuid.uuid4())[:13].upper()
            order.subtotal = cart.get_total_price()
            order.shipping_charge = 40 if order.subtotal < 500 else 0  # Free shipping above 500
            order.tax = order.subtotal * 0.18  # 18% GST
            order.total = order.subtotal + order.shipping_charge + order.tax
            order.save()
            
            # Save order items
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity']
                )
            
            # Clear the cart
            cart.clear()
            
            # Save address if requested
            if form.cleaned_data['save_address']:
                ShippingAddress.objects.create(
                    user=request.user,
                    first_name=form.cleaned_data['first_name'],
                    last_name=form.cleaned_data['last_name'],
                    address=form.cleaned_data['address'],
                    postal_code=form.cleaned_data['postal_code'],
                    city=form.cleaned_data['city'],
                    state=form.cleaned_data['state'],
                    country=form.cleaned_data['country'],
                    phone=form.cleaned_data['phone'],
                    is_default=False
                )
            
            messages.success(request, f"Order placed! Please complete payment.")
            return redirect('orders:payment', order_id=order.order_id)
    else:
        # Try to pre-fill with default address
        try:
            default_address = ShippingAddress.objects.get(user=request.user, is_default=True)
            initial_data = {
                'first_name': default_address.first_name,
                'last_name': default_address.last_name,
                'address': default_address.address,
                'postal_code': default_address.postal_code,
                'city': default_address.city,
                'state': default_address.state,
                'country': default_address.country,
                'phone': default_address.phone,
            }
            form = OrderCreateForm(initial=initial_data)
        except ShippingAddress.DoesNotExist:
            form = OrderCreateForm()
    
    return render(request, 'orders/order_create.html', {
        'cart': cart,
        'form': form,
    })

@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user).order_by('-created')
    return render(request, 'orders/order_list.html', {'orders': orders})

@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, order_id=order_id, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})

@login_required
def address_list(request):
    addresses = ShippingAddress.objects.filter(user=request.user)
    return render(request, 'users/addresses.html', {'addresses': addresses})

@login_required
def add_address(request):
    if request.method == 'POST':
        address = ShippingAddress.objects.create(
            user=request.user,
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            address=request.POST.get('address'),
            postal_code=request.POST.get('postal_code'),
            city=request.POST.get('city'),
            state=request.POST.get('state'),
            country=request.POST.get('country', 'India'),
            phone=request.POST.get('phone'),
            is_default=request.POST.get('is_default') == 'on'
        )
        messages.success(request, "Address added successfully!")
        return redirect('orders:address_list')
    
    return render(request, 'users/add_address.html')

@login_required
def set_default_address(request, address_id):
    address = get_object_or_404(ShippingAddress, id=address_id, user=request.user)
    address.is_default = True
    address.save()
    messages.success(request, "Default address updated!")
    return redirect('orders:address_list')



@login_required
def payment(request, order_id):
    order = get_object_or_404(Order, order_id=order_id, user=request.user)
    
    if request.method == 'POST':
        payment_method = request.POST.get('payment_method', 'Card')
        
        # Simulate payment processing
        order.paid = True
        order.payment_status = 'completed' if payment_method != 'COD' else 'pending'
        order.payment_method = payment_method
        order.transaction_id = f"TXN-{str(uuid.uuid4())[:8].upper()}" if payment_method != 'COD' else None
        order.save()
        
        messages.success(request, "Payment successful! Your order has been placed.")
        return redirect('orders:order_detail', order_id=order.order_id)
        
    return render(request, 'orders/payment.html', {'order': order})
