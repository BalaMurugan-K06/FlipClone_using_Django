from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('create/', views.order_create, name='order_create'),
    path('', views.order_list, name='order_list'),
    path('<str:order_id>/', views.order_detail, name='order_detail'),
    path('payment/<str:order_id>/', views.payment, name='payment'),
    path('addresses/', views.address_list, name='address_list'),
    path('addresses/add/', views.add_address, name='add_address'),
    path('addresses/set-default/<int:address_id>/', views.set_default_address, name='set_default_address'),
    
]




























































