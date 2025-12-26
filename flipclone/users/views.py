from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from .forms import  UserUpdateForm, ProfileUpdateForm, UserRegistrationForm
from .forms import CustomUserCreationForm, LoginForm
from .models import User, UserProfile
from products.models import ProductNotification





def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'users/register.html', {'form': form})

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()   # 🔥 SAVES TO auth_user TABLE
            UserProfile.objects.create(user=user)  # 🔥 SAVES profile

            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('users:profile')

        else:
            print("FORM ERRORS:", form.errors)  # 🔍 DEBUG
            messages.error(request, 'Fix the errors below.')

    else:
        form = CustomUserCreationForm()

    return render(request, 'users/register.html', {'form': form})


def user_login(request):
    if request.user.is_authenticated:
        return redirect('users:profile')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            messages.success(request, f"Welcome {user.username}!")
            return redirect('users:profile')   # 🔥 redirect to profile

        else:
            messages.error(request, "Invalid username or password")

    else:
        form = AuthenticationForm()

    return render(request, 'users/login.html', {'form': form})



@login_required
def user_logout(request):
    logout(request)
    messages.info(request, "You have successfully logged out.")
    return redirect('home')

@login_required
def profile(request):
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=request.user.profile
        )

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Your profile has been updated!')
            return redirect('users:profile')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=request.user.profile)

    context = {
        'user_form': user_form,
        'profile_form': profile_form,
    }
    return render(request, 'users/profile.html', context)


@login_required
def order_history(request):
    orders = request.user.orders.all().order_by('-created')
    return render(request, 'users/order_history.html', {'orders': orders})


@login_required
def profile(request):
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, 
                                        instance=request.user.profile)
        
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Your profile has been updated!')
            return redirect('users:profile')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=request.user.profile)
    
    # Get recent data for the profile page
    recent_orders = request.user.orders.all().order_by('-created')[:5] if hasattr(request.user, 'orders') else []
    wishlist_count = request.user.wishlists.count() if hasattr(request.user, 'wishlists') else 0
    
    context = {
        'user_form': user_form,
        'profile_form': profile_form,
        'recent_orders': recent_orders,
        'wishlist_count': wishlist_count,
        'recently_viewed': [],  # You can populate this if you have a recently viewed model
    }
    
    return render(request, 'users/profile.html', context)





# from django.shortcuts import render, redirect
# from django.contrib.auth import login, logout
# from django.contrib.auth.decorators import login_required
# from django.contrib import messages

# from .forms import (
#     CustomUserCreationForm,
#     LoginForm,
#     UserUpdateForm,
#     ProfileUpdateForm
# )


# # ============================
# # REGISTER
# # ============================

# def register_view(request):
#     if request.user.is_authenticated:
#         return redirect('home')

#     if request.method == 'POST':
#         form = CustomUserCreationForm(request.POST)
#         if form.is_valid():
#             user = form.save()

#             login(request, user)
#             messages.success(request, 'Registration successful! Welcome.')
#             return redirect('home')
#         else:
#             messages.error(request, 'Please correct the errors below.')
#     else:
#         form = CustomUserCreationForm()

#     return render(request, 'users/register.html', {
#         'form': form,
#         'max_date': '2007-12-12'
#     })


# # ============================
# # LOGIN (EMAIL BASED)
# # ============================

# def user_login(request):
#     if request.user.is_authenticated:
#         return redirect('users:profile')

#     if request.method == 'POST':
#         form = LoginForm(request.POST)
#         if form.is_valid():
#             user = form.cleaned_data['user']
#             login(request, user)
#             messages.success(request, 'Login successful!')
#             return redirect(request.GET.get('next', 'users:profile'))
#         else:
#             messages.error(request, 'Invalid email or password.')
#     else:
#         form = LoginForm()

#     return render(request, 'users/login.html', {'form': form})


# # ============================
# # LOGOUT
# # ============================

# @login_required
# def user_logout(request):
#     logout(request)
#     messages.info(request, 'You have successfully logged out.')
#     return redirect('home')


# # ============================
# # PROFILE
# # ============================

# @login_required
# def profile(request):
#     if request.method == 'POST':
#         user_form = UserUpdateForm(
#             request.POST,
#             instance=request.user
#         )
#         profile_form = ProfileUpdateForm(
#             request.POST,
#             request.FILES,
#             instance=request.user.profile
#         )

#         if user_form.is_valid() and profile_form.is_valid():
#             user_form.save()
#             profile_form.save()
#             messages.success(request, 'Your profile has been updated!')
#             return redirect('users:profile')
#     else:
#         user_form = UserUpdateForm(instance=request.user)
#         profile_form = ProfileUpdateForm(instance=request.user.profile)

#     recent_orders = (
#         request.user.orders.all().order_by('-created')[:5]
#         if hasattr(request.user, 'orders')
#         else []
#     )

#     wishlist_items = []
#     if hasattr(request.user, 'wishlist'):
#         # Assuming one wishlist per user for now, or getting all products from all wishlists
#         for wl in request.user.wishlist.all():
#             wishlist_items.extend(wl.products.all())
#     # Remove duplicates
#     wishlist_items = list(set(wishlist_items))

#     # Notifications
#     notifications = ProductNotification.objects.filter(email=request.user.email, notified=False).order_by('-created_at')

#     return render(request, 'users/profile.html', {
#         'user_form': user_form,
#         'profile_form': profile_form,
#         'recent_orders': recent_orders,
#         'wishlist_count': len(wishlist_items),
#         'wishlist_items': wishlist_items,
#         'notifications': notifications,
#         'recently_viewed': [],
#     })


# # ============================
# # ORDER HISTORY
# # ============================

# @login_required
# def order_history(request):
#     orders = request.user.orders.all().order_by('-created')
#     return render(request, 'users/order_history.html', {
#         'orders': orders
#     })
