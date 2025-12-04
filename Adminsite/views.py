from django.shortcuts import render
from django.db.models import Sum
from .models import Product, Order, OrderItem, Customer, Category, Brand
import json
from django.db import models
from django.apps import apps


# Admin Dashboard View

def admin_dashboard(request):
    total_products = Product.objects.count()
    total_orders = Order.objects.count()
    total_sales = OrderItem.objects.aggregate(total_sales=models.Sum('quantity'))['total_sales'] or 0
    


    top_product = (
        OrderItem.objects.values('product__name')
        .annotate(total_qty=Sum('quantity'))
        .order_by('-total_qty')
        .first()
    )
    low_product = (
        OrderItem.objects.values('product__name')
        .annotate(total_qty=Sum('quantity'))
        .order_by('total_qty')
        .first()
    )


    sales_labels = [top_product['product__name'] if top_product else 'N/A',
                    low_product['product__name'] if low_product else 'N/A']
    sales_data = [top_product['total_qty'] if top_product else 0,
                  low_product['total_qty'] if low_product else 0]

    context = {
        'total_products': total_products,
        'total_orders': total_orders,
        'total_sales': total_sales,
        'top_product': top_product['product__name'] if top_product else 'Not available',
        'low_product': low_product['product__name'] if low_product else 'Not available',
        'sales_labels': sales_labels,
        'sales_data': sales_data,
    }

    return render(request, 'custom_dashboard.html', context)





Product = apps.get_model('Adminsite', 'Product')
Customer = apps.get_model('Adminsite', 'Customer')
Order = apps.get_model('Adminsite', 'Order')
OrderItem = apps.get_model('Adminsite', 'OrderItem')
Category = apps.get_model('Adminsite', 'Category')
Brand = apps.get_model('Adminsite', 'Brand')

# Admin Detail View

def admin_detail(request):
    data_type = request.GET.get('type', '').lower()
    items = []
    fields = []
    model = None

    model_map = {
        'products': Product,
        'customers': Customer,
        'orders': Order,
        'order_items': OrderItem,
        'categories': Category,
        'brands': Brand,
    }

    if data_type in model_map:
        model = model_map[data_type]
        items = model.objects.all()

        if items.exists():
            fields = [field.name for field in model._meta.fields if not field.name.startswith('_')]

    context = {
        'type': data_type,
        'items': items,
        'fields': fields,
    }
    return render(request, 'admin_detail.html', context)



# Product Views


def products_list(request):
    products = Product.objects.select_related('category', 'brand').all()
    return render(request, 'products_list.html', {'products': products})



# Order Views


def orders_list(request):
    orders = Order.objects.select_related('customer__user').all()
    return render(request, 'orders_list.html', {'orders': orders})




def order_items_list(request):
    order_items = OrderItem.objects.select_related('order', 'product').all()
    return render(request, 'order_items_list.html', {'order_items': order_items})


# Customer Views  


def customers_list(request):
    customers = Customer.objects.select_related('user').all()
    return render(request, 'customers_list.html', {'customers': customers})


# Category Views


def categories_list(request):
    categories = Category.objects.all()
    return render(request, 'categories_list.html', {'categories': categories})


# Brand Views


def brands_list(request):
    brands = Brand.objects.all()
    return render(request, 'brands_list.html', {'brands': brands})

