from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib import messages
from Adminsite.models import Product
import json

def cart_count(request):
    """Return cart count as JSON"""
    cart = request.session.get('cart', {})
    total_items = sum(cart.values())
    return JsonResponse({'cart_count': total_items})

def add_to_cart(request, product_id):
    """Add product to cart"""
    if request.method == 'POST':
        product = get_object_or_404(Product, id=product_id)
        quantity = int(request.POST.get('quantity', 1))
        
        # Get cart from session
        cart = request.session.get('cart', {})
        
        # Add or update product in cart
        if str(product_id) in cart:
            cart[str(product_id)] += quantity
        else:
            cart[str(product_id)] = quantity
        
        # Save cart to session
        request.session['cart'] = cart
        
        # Calculate total items in cart
        total_items = sum(cart.values())
        
        return JsonResponse({
            'success': True,
            'message': f'{product.name} added to cart!',
            'cart_count': total_items
        })
    
    return JsonResponse({'success': False, 'message': 'Invalid request'})

def update_cart(request, product_id):
    """Update product quantity in cart"""
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        cart = request.session.get('cart', {})
        
        if quantity > 0:
            cart[str(product_id)] = quantity
        else:
            cart.pop(str(product_id), None)
        
        request.session['cart'] = cart
        messages.success(request, 'Cart updated successfully!')
        
    return redirect('store:cart')

def remove_from_cart(request, product_id):
    """Remove product from cart"""
    cart = request.session.get('cart', {})
    cart.pop(str(product_id), None)
    request.session['cart'] = cart
    messages.success(request, 'Product removed from cart!')
    return redirect('store:cart')

def clear_cart(request):
    """Clear all items from cart"""
    request.session['cart'] = {}
    messages.success(request, 'Cart cleared!')
    return redirect('store:cart')

def cart_view(request):
    """Display cart contents"""
    cart = request.session.get('cart', {})
    cart_items = []
    total_price = 0
    
    for product_id, quantity in cart.items():
        try:
            product = Product.objects.get(id=product_id)
            item_total = (product.discounted_price or product.price) * quantity
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'total': item_total
            })
            total_price += item_total
        except Product.DoesNotExist:
            # Remove invalid product from cart
            cart.pop(product_id, None)
    
    # Update session if we removed invalid products
    request.session['cart'] = cart
    
    context = {
        'cart_items': cart_items,
        'total_price': total_price,
        'cart_count': sum(cart.values())
    }
    
    return render(request, 'store/cart.html', context)
