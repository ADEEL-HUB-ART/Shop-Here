from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from django.conf import settings
from Adminsite.models import Order, Payment, PaymentMethod, ShippingAddress, Customer
import stripe
import json

# Set Stripe API key (you'll need to add this to settings)
stripe.api_key = getattr(settings, 'STRIPE_SECRET_KEY', 'sk_test_your_stripe_secret_key_here')

@login_required
def checkout(request):
    """Display checkout page with payment options"""
    # Get or create customer
    customer, created = Customer.objects.get_or_create(user=request.user)
    
    # Get cart items from session (you'll need to implement cart functionality)
    cart = request.session.get('cart', {})
    if not cart:
        messages.error(request, 'Your cart is empty.')
        return redirect('store:product_list')
    
    # Calculate total
    total = 0
    cart_items = []
    for product_id, quantity in cart.items():
        try:
            from Adminsite.models import Product
            product = Product.objects.get(id=product_id)
            price = product.discounted_price or product.price
            subtotal = price * quantity
            total += subtotal
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'price': price,
                'subtotal': subtotal
            })
        except Product.DoesNotExist:
            continue
    
    # Get available payment methods
    payment_methods = PaymentMethod.objects.filter(is_active=True)
    
    context = {
        'cart_items': cart_items,
        'total': total,
        'payment_methods': payment_methods,
        'stripe_public_key': getattr(settings, 'STRIPE_PUBLIC_KEY', 'pk_test_your_stripe_public_key_here')
    }
    
    return render(request, 'store/checkout.html', context)

@login_required
def process_payment(request):
    """Process payment based on selected method"""
    if request.method != 'POST':
        return JsonResponse({'error': 'Invalid request method'}, status=405)
    
    try:
        data = json.loads(request.body)
        payment_method_id = data.get('payment_method')
        shipping_data = data.get('shipping_address')
        
        # Get or create customer
        customer, created = Customer.objects.get_or_create(user=request.user)
        
        # Get cart from session
        cart = request.session.get('cart', {})
        if not cart:
            return JsonResponse({'error': 'Cart is empty'}, status=400)
        
        # Calculate total
        total = 0
        order_items = []
        for product_id, quantity in cart.items():
            try:
                from Adminsite.models import Product
                product = Product.objects.get(id=product_id)
                price = product.discounted_price or product.price
                total += price * quantity
                order_items.append({
                    'product': product,
                    'quantity': quantity,
                    'price': price
                })
            except Product.DoesNotExist:
                continue
        
        # Create order
        order = Order.objects.create(
            customer=customer,
            total_price=total
        )
        
        # Create order items
        from Adminsite.models import OrderItem
        for item in order_items:
            OrderItem.objects.create(
                order=order,
                product=item['product'],
                quantity=item['quantity'],
                price=item['price']
            )
        
        # Create shipping address
        ShippingAddress.objects.create(
            order=order,
            full_name=shipping_data.get('full_name'),
            address_line_1=shipping_data.get('address_line_1'),
            address_line_2=shipping_data.get('address_line_2', ''),
            city=shipping_data.get('city'),
            state=shipping_data.get('state'),
            postal_code=shipping_data.get('postal_code'),
            country=shipping_data.get('country', 'United States'),
            phone_number=shipping_data.get('phone_number', '')
        )
        
        # Get payment method
        payment_method = PaymentMethod.objects.get(id=payment_method_id)
        
        if payment_method.name == 'stripe':
            return process_stripe_payment(request, order, payment_method, total)
        elif payment_method.name == 'cod':
            return process_cod_payment(request, order, payment_method, total)
        else:
            return JsonResponse({'error': 'Invalid payment method'}, status=400)
            
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def process_stripe_payment(request, order, payment_method, total):
    """Process Stripe payment"""
    try:
        # Check if using placeholder key
        if settings.STRIPE_SECRET_KEY == 'sk_test_51234567890abcdef':
            # For demo purposes, simulate successful payment
            payment = Payment.objects.create(
                order=order,
                payment_method=payment_method,
                amount=total,
                stripe_payment_intent_id='pi_demo_' + str(order.id),
                stripe_client_secret='pi_demo_client_secret',
                status='succeeded',
                notes='Demo payment - Replace with real Stripe keys'
            )
            
            # Update order status
            order.status = 'processing'
            order.save()
            
            # Clear cart
            request.session['cart'] = {}
            
            return JsonResponse({
                'success': True,
                'demo_mode': True,
                'message': 'Demo payment successful - Replace Stripe keys for real payments',
                'order_id': order.id,
                'payment_id': payment.id
            })
        
        # Real Stripe processing
        intent = stripe.PaymentIntent.create(
            amount=int(total * 100),  # Stripe expects amount in cents
            currency='usd',
            metadata={'order_id': order.id}
        )
        
        # Create payment record
        payment = Payment.objects.create(
            order=order,
            payment_method=payment_method,
            amount=total,
            stripe_payment_intent_id=intent.id,
            stripe_client_secret=intent.client_secret,
            status='pending'
        )
        
        return JsonResponse({
            'success': True,
            'client_secret': intent.client_secret,
            'order_id': order.id,
            'payment_id': payment.id
        })
        
    except Exception as e:
        return JsonResponse({'error': f'Stripe error: {str(e)}'}, status=500)

def process_cod_payment(request, order, payment_method, total):
    """Process Cash on Delivery payment"""
    try:
        # Create payment record for COD
        payment = Payment.objects.create(
            order=order,
            payment_method=payment_method,
            amount=total,
            status='pending',
            notes='Cash on Delivery - Payment will be collected upon delivery'
        )
        
        # Update order status
        order.status = 'processing'
        order.save()
        
        # Clear cart
        request.session['cart'] = {}
        
        return JsonResponse({
            'success': True,
            'message': 'Order placed successfully! Payment will be collected upon delivery.',
            'order_id': order.id,
            'payment_id': payment.id
        })
        
    except Exception as e:
        return JsonResponse({'error': f'COD error: {str(e)}'}, status=500)

@csrf_exempt
def stripe_webhook(request):
    """Handle Stripe webhooks"""
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
    endpoint_secret = getattr(settings, 'STRIPE_WEBHOOK_SECRET', '')
    
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, endpoint_secret
        )
    except ValueError:
        return JsonResponse({'error': 'Invalid payload'}, status=400)
    except stripe.error.SignatureVerificationError:
        return JsonResponse({'error': 'Invalid signature'}, status=400)
    
    # Handle the event
    if event['type'] == 'payment_intent.succeeded':
        payment_intent = event['data']['object']
        
        try:
            # Find the payment record
            payment = Payment.objects.get(
                stripe_payment_intent_id=payment_intent['id']
            )
            
            # Update payment status
            payment.status = 'completed'
            payment.transaction_id = payment_intent['id']
            payment.save()
            
            # Update order status
            payment.order.status = 'processing'
            payment.order.save()
            
        except Payment.DoesNotExist:
            pass
    
    elif event['type'] == 'payment_intent.payment_failed':
        payment_intent = event['data']['object']
        
        try:
            payment = Payment.objects.get(
                stripe_payment_intent_id=payment_intent['id']
            )
            payment.status = 'failed'
            payment.save()
            
        except Payment.DoesNotExist:
            pass
    
    return JsonResponse({'status': 'success'})

@login_required
def order_success(request, order_id):
    """Display order success page"""
    order = get_object_or_404(Order, id=order_id, customer__user=request.user)
    
    context = {
        'order': order,
        'payment': getattr(order, 'payment', None)
    }
    
    return render(request, 'store/order_success.html', context)
