from django.urls import path, include
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('category/<slug:slug>/', views.product_list, name='product_category'),
    path('<int:id>/<slug:slug>/', views.product_detail, name='product_detail'),
    path('<int:product_id>/review/', views.add_review, name='add_review'),
    path('wishlist/add/<int:product_id>/', views.add_to_wishlist, name='add_to_wishlist'),
    path('notify/add/', views.add_notification, name='add_notification'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]