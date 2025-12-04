# adminpanel/urls.py

# shop/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('dash/', views.admin_dashboard, name='custom_dashboard'),
    path('details/', views.admin_detail, name='admin_detail'),
    path('products/', views.products_list, name='products_list'),
    path('orders/', views.orders_list, name='orders_list'),
    path('order-items/', views.order_items_list, name='order_items_list'),
    path('customers/', views.customers_list, name='customers_list'),
    path('categories/', views.categories_list, name='categories_list'),
    path('brands/', views.brands_list, name='brands_list'),
]
