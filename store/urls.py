from django.urls import path
from . import views, cart_views, payment_views

app_name = 'store'

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.product_list, name='product_list'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    
    # Cart URLs
    path('cart/', cart_views.cart_view, name='cart'),
    path('cart/add/<int:product_id>/', cart_views.add_to_cart, name='add_to_cart'),
    path('cart/update/<int:product_id>/', cart_views.update_cart, name='update_cart'),
    path('cart/remove/<int:product_id>/', cart_views.remove_from_cart, name='remove_from_cart'),
    path('cart/clear/', cart_views.clear_cart, name='clear_cart'),
    path('cart/count/', cart_views.cart_count, name='cart_count'),
    
    # Payment URLs
    path('checkout/', payment_views.checkout, name='checkout'),
    path('process-payment/', payment_views.process_payment, name='process_payment'),
    path('stripe-webhook/', payment_views.stripe_webhook, name='stripe_webhook'),
    path('order-success/<int:order_id>/', payment_views.order_success, name='order_success'),
    
    # Auth
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
]
