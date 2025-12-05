from django.urls import path
from . import payment_views

app_name = 'payments'

urlpatterns = [
    path('checkout/', payment_views.checkout, name='checkout'),
    path('process-payment/', payment_views.process_payment, name='process_payment'),
    path('stripe-webhook/', payment_views.stripe_webhook, name='stripe_webhook'),
    path('order-success/<int:order_id>/', payment_views.order_success, name='order_success'),
]
