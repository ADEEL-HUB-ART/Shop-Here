from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from Adminsite.models import Product, Category, Brand, Customer
import json

def home(request):
    """Homepage with products"""
    products = Product.objects.all()[:8]
    categories = Category.objects.all()[:6]
    
    context = {
        'products': products,
        'categories': categories,
    }
    return render(request, 'store/home.html', context)

def product_list(request):
    """Product listing page with filters"""
    products = Product.objects.all()
    categories = Category.objects.all()
    brands = Brand.objects.all()
    
    # Search
    search = request.GET.get('search')
    if search:
        products = products.filter(name__icontains=search)
    
    # Category filter
    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)
    
    # Brand filter
    brand_id = request.GET.get('brand')
    if brand_id:
        products = products.filter(brand_id=brand_id)
    
    # Price filter
    price_range = request.GET.get('price')
    if price_range:
        if price_range == '0-50':
            products = products.filter(price__lte=50)
        elif price_range == '50-100':
            products = products.filter(price__gte=50, price__lte=100)
        elif price_range == '100-500':
            products = products.filter(price__gte=100, price__lte=500)
        elif price_range == '500+':
            products = products.filter(price__gte=500)
    
    # Sorting
    sort_by = request.GET.get('sort')
    if sort_by == 'price_low':
        products = products.order_by('price')
    elif sort_by == 'price_high':
        products = products.order_by('-price')
    elif sort_by == 'name':
        products = products.order_by('name')
    
    context = {
        'products': products,
        'categories': categories,
        'brands': brands,
        'search_query': search,
        'selected_category': category_id,
        'selected_brand': brand_id,
        'selected_price': price_range,
        'sort_by': sort_by,
    }
    return render(request, 'store/products.html', context)

def product_detail(request, product_id):
    """Product detail page"""
    product = get_object_or_404(Product, id=product_id)
    related_products = Product.objects.filter(category=product.category).exclude(id=product.id)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'store/product_detail.html', context)

def get_cart_items(request):
    """Get cart items from session"""
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    
    for product_id, quantity in cart.items():
        try:
            product = Product.objects.get(id=product_id)
            item_total = float(product.discounted_price or product.price) * quantity
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'total': item_total
            })
            total += item_total
        except Product.DoesNotExist:
            pass
    
    return cart_items, total

def cart_view(request):
    """Shopping cart page"""
    cart_items, total = get_cart_items(request)
    
    context = {
        'cart_items': cart_items,
        'total': total,
        'tax': total * 0.1,  # 10% tax
        'shipping': 10 if total < 100 else 0,  # Free shipping over $100
        'grand_total': total + (total * 0.1) + (10 if total < 100 else 0),
    }
    return render(request, 'store/cart.html', context)

@require_POST
def add_to_cart(request):
    """Add product to cart"""
    try:
        data = json.loads(request.body)
        product_id = str(data.get('product_id'))
        quantity = int(data.get('quantity', 1))
        
        product = Product.objects.get(id=product_id)
        
        if product.stock < quantity:
            return JsonResponse({
                'success': False,
                'message': 'Not enough stock available'
            })
        
        cart = request.session.get('cart', {})
        
        if product_id in cart:
            cart[product_id] += quantity
        else:
            cart[product_id] = quantity
        
        request.session['cart'] = cart
        
        # Calculate cart count
        cart_count = sum(cart.values())
        
        return JsonResponse({
            'success': True,
            'message': f'{product.name} added to cart',
            'cart_count': cart_count
        })
        
    except Product.DoesNotExist:
        return JsonResponse({
            'success': False,
            'message': 'Product not found'
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': 'Error adding to cart'
        })

@require_POST
def update_cart(request):
    """Update cart item quantity"""
    try:
        data = json.loads(request.body)
        product_id = str(data.get('product_id'))
        quantity = int(data.get('quantity'))
        
        cart = request.session.get('cart', {})
        
        if quantity <= 0:
            if product_id in cart:
                del cart[product_id]
        else:
            cart[product_id] = quantity
        
        request.session['cart'] = cart
        
        cart_items, total = get_cart_items(request)
        cart_count = sum(cart.values())
        
        return JsonResponse({
            'success': True,
            'cart_count': cart_count,
            'total': total
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': 'Error updating cart'
        })

@require_POST
def remove_from_cart(request):
    """Remove item from cart"""
    try:
        data = json.loads(request.body)
        product_id = str(data.get('product_id'))
        
        cart = request.session.get('cart', {})
        
        if product_id in cart:
            del cart[product_id]
        
        request.session['cart'] = cart
        
        cart_items, total = get_cart_items(request)
        cart_count = sum(cart.values())
        
        return JsonResponse({
            'success': True,
            'cart_count': cart_count,
            'total': total
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': 'Error removing from cart'
        })

def get_cart_count(request):
    """Get cart count for navbar"""
    cart = request.session.get('cart', {})
    return JsonResponse({'cart_count': sum(cart.values())})

@login_required
def checkout(request):
    """Checkout page"""
    cart_items, total = get_cart_items(request)
    
    if not cart_items:
        messages.error(request, 'Your cart is empty')
        return redirect('cart')
    
    context = {
        'cart_items': cart_items,
        'subtotal': total,
        'tax': total * 0.1,
        'shipping': 10 if total < 100 else 0,
        'total': total + (total * 0.1) + (10 if total < 100 else 0),
    }
    return render(request, 'store/checkout.html', context)

@login_required
@require_POST
def place_order(request):
    """Place order"""
    try:
        cart_items, total = get_cart_items(request)
        
        if not cart_items:
            return JsonResponse({
                'success': False,
                'message': 'Cart is empty'
            })
        
        # Here you would create order in database
        # For now, just clear cart
        request.session['cart'] = {}
        
        return JsonResponse({
            'success': True,
            'message': 'Order placed successfully!'
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': 'Error placing order'
        })

def login_view(request):
    """User login"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('store:home')
        else:
            messages.error(request, 'Invalid username or password')
    
    return render(request, 'store/login.html')

def register_view(request):
    """User registration"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
        elif User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered')
        else:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name
            )
            Customer.objects.create(user=user)
            messages.success(request, 'Account created successfully!')
            return redirect('store:login')
    
    return render(request, 'store/register.html')

def logout_view(request):
    """User logout"""
    logout(request)
    messages.success(request, 'Logged out successfully')
    return redirect('store:home')
