from django.core.management.base import BaseCommand
from Adminsite.models import Category, Brand, Product, ProductImage
from django.core.files.base import ContentFile
import requests
from io import BytesIO
import random

class Command(BaseCommand):
    help = 'Add more products across all categories and brands'

    def download_image(self, url, filename):
        """Download image from URL and return ContentFile"""
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                return ContentFile(response.content, filename)
        except Exception as e:
            self.stdout.write(f'Failed to download image: {e}')
        return None

    def handle(self, *args, **options):
        self.stdout.write('Adding more products across all categories and brands...')

        # Extended Products Data
        products_data = [
            # Electronics - Apple
            {
                'name': 'iPad Pro 12.9-inch',
                'description': 'The ultimate iPad experience with M2 chip, Liquid Retina XDR display, and all-day battery life.',
                'price': 1099.00,
                'discounted_price': 999.00,
                'category': 'Electronics',
                'brand': 'Apple',
                'stock': 35,
                'image_url': 'https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'AirPods Pro (2nd Gen)',
                'description': 'Active Noise Cancellation, Adaptive Transparency, and Personalized Spatial Audio.',
                'price': 249.00,
                'discounted_price': 199.00,
                'category': 'Electronics',
                'brand': 'Apple',
                'stock': 80,
                'image_url': 'https://images.unsplash.com/photo-1606220945770-b5b6c2c55bf1?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            
            # Electronics - Samsung
            {
                'name': 'Samsung Galaxy Tab S9',
                'description': 'Premium Android tablet with S Pen included. Perfect for productivity and creativity.',
                'price': 799.00,
                'discounted_price': 699.00,
                'category': 'Electronics',
                'brand': 'Samsung',
                'stock': 25,
                'image_url': 'https://images.unsplash.com/photo-1561154464-82e9adf32764?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Samsung Galaxy Buds2 Pro',
                'description': 'Intelligent Active Noise Cancellation and 360 Audio for an immersive experience.',
                'price': 229.00,
                'discounted_price': 179.00,
                'category': 'Electronics',
                'brand': 'Samsung',
                'stock': 60,
                'image_url': 'https://images.unsplash.com/photo-1590658268037-6bf12165a8df?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            
            # Electronics - Sony
            {
                'name': 'Sony PlayStation 5',
                'description': 'Experience lightning-fast loading with an ultra-high speed SSD and deeper immersion.',
                'price': 499.00,
                'category': 'Electronics',
                'brand': 'Sony',
                'stock': 15,
                'image_url': 'https://images.unsplash.com/photo-1606144042614-b2417e99c4e3?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Sony Alpha a7 IV',
                'description': 'Full-frame mirrorless camera with 33MP sensor and advanced video capabilities.',
                'price': 2498.00,
                'discounted_price': 2299.00,
                'category': 'Electronics',
                'brand': 'Sony',
                'stock': 8,
                'image_url': 'https://images.unsplash.com/photo-1502920917128-1aa500764cbd?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            
            # Electronics - Dell
            {
                'name': 'Dell Alienware Aurora R15',
                'description': 'High-performance gaming desktop with latest Intel processors and NVIDIA graphics.',
                'price': 1899.00,
                'discounted_price': 1699.00,
                'category': 'Electronics',
                'brand': 'Dell',
                'stock': 12,
                'image_url': 'https://images.unsplash.com/photo-1593640408182-31c70c8268f5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Dell UltraSharp 27" Monitor',
                'description': '4K USB-C monitor with excellent color accuracy for professionals.',
                'price': 649.00,
                'discounted_price': 549.00,
                'category': 'Electronics',
                'brand': 'Dell',
                'stock': 30,
                'image_url': 'https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            
            # Electronics - HP
            {
                'name': 'HP Spectre x360',
                'description': 'Premium 2-in-1 laptop with 360-degree hinge and long battery life.',
                'price': 1299.00,
                'discounted_price': 1149.00,
                'category': 'Electronics',
                'brand': 'HP',
                'stock': 20,
                'image_url': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'HP LaserJet Pro Printer',
                'description': 'Fast, reliable printing for home office and small business needs.',
                'price': 199.00,
                'discounted_price': 159.00,
                'category': 'Electronics',
                'brand': 'HP',
                'stock': 45,
                'image_url': 'https://images.unsplash.com/photo-1612198188060-c7c2a3b66eae?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            
            # Electronics - Canon
            {
                'name': 'Canon EOS R5',
                'description': 'Professional mirrorless camera with 45MP sensor and 8K video recording.',
                'price': 3899.00,
                'discounted_price': 3599.00,
                'category': 'Electronics',
                'brand': 'Canon',
                'stock': 5,
                'image_url': 'https://images.unsplash.com/photo-1606983340126-99ab4feaa64a?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Canon PIXMA Printer',
                'description': 'All-in-one wireless printer perfect for home and office use.',
                'price': 149.00,
                'discounted_price': 119.00,
                'category': 'Electronics',
                'brand': 'Canon',
                'stock': 40,
                'image_url': 'https://images.unsplash.com/photo-1612198188060-c7c2a3b66eae?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            
            # Fashion - Nike
            {
                'name': 'Nike Air Force 1',
                'description': 'Classic basketball shoe with timeless style and all-day comfort.',
                'price': 110.00,
                'discounted_price': 89.00,
                'category': 'Fashion',
                'brand': 'Nike',
                'stock': 90,
                'image_url': 'https://images.unsplash.com/photo-1549298916-b41d501d3772?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Nike Tech Fleece Hoodie',
                'description': 'Premium fleece hoodie with modern fit and innovative thermal regulation.',
                'price': 90.00,
                'discounted_price': 72.00,
                'category': 'Fashion',
                'brand': 'Nike',
                'stock': 65,
                'image_url': 'https://images.unsplash.com/photo-1556821840-3a63f95609a7?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Nike Pro Training Shorts',
                'description': 'Dri-FIT technology wicks sweat away. Perfect for training and workouts.',
                'price': 45.00,
                'discounted_price': 35.00,
                'category': 'Fashion',
                'brand': 'Nike',
                'stock': 120,
                'image_url': 'https://images.unsplash.com/photo-1506629905607-d9b1b2e3d3b1?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            
            # Sports & Fitness - Adidas
            {
                'name': 'Adidas Stan Smith',
                'description': 'Iconic tennis shoe with clean design and premium leather upper.',
                'price': 80.00,
                'discounted_price': 64.00,
                'category': 'Sports & Fitness',
                'brand': 'Adidas',
                'stock': 85,
                'image_url': 'https://images.unsplash.com/photo-1560769629-975ec94e6a86?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Adidas Tiro Training Pants',
                'description': 'Slim-fit training pants with moisture-absorbing AEROREADY technology.',
                'price': 55.00,
                'discounted_price': 44.00,
                'category': 'Sports & Fitness',
                'brand': 'Adidas',
                'stock': 75,
                'image_url': 'https://images.unsplash.com/photo-1506629905607-d9b1b2e3d3b1?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Adidas Performance Backpack',
                'description': 'Durable backpack with multiple compartments for sports and daily use.',
                'price': 65.00,
                'discounted_price': 52.00,
                'category': 'Sports & Fitness',
                'brand': 'Adidas',
                'stock': 50,
                'image_url': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            
            # Home & Garden Products
            {
                'name': 'Smart Home Security Camera',
                'description': '1080p HD wireless security camera with night vision and mobile app control.',
                'price': 129.00,
                'discounted_price': 99.00,
                'category': 'Home & Garden',
                'brand': 'Samsung',
                'stock': 40,
                'image_url': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'LED Smart Bulb Set',
                'description': 'Color-changing smart bulbs compatible with Alexa and Google Assistant.',
                'price': 79.00,
                'discounted_price': 59.00,
                'category': 'Home & Garden',
                'brand': 'Samsung',
                'stock': 60,
                'image_url': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Wireless Bluetooth Speaker',
                'description': 'Portable speaker with 360-degree sound and 12-hour battery life.',
                'price': 149.00,
                'discounted_price': 119.00,
                'category': 'Home & Garden',
                'brand': 'Sony',
                'stock': 35,
                'image_url': 'https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            
            # Beauty & Health Products
            {
                'name': 'Premium Skincare Set',
                'description': 'Complete skincare routine with cleanser, serum, and moisturizer.',
                'price': 89.00,
                'discounted_price': 69.00,
                'category': 'Beauty & Health',
                'brand': 'Samsung',
                'stock': 45,
                'image_url': 'https://images.unsplash.com/photo-1556228578-8c89e6adf883?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Fitness Tracker Watch',
                'description': 'Advanced fitness tracking with heart rate monitor and GPS.',
                'price': 199.00,
                'discounted_price': 159.00,
                'category': 'Beauty & Health',
                'brand': 'Samsung',
                'stock': 30,
                'image_url': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            
            # Books Category
            {
                'name': 'Programming Fundamentals Book',
                'description': 'Comprehensive guide to programming concepts and best practices.',
                'price': 49.99,
                'discounted_price': 39.99,
                'category': 'Books',
                'brand': 'Apple',
                'stock': 100,
                'image_url': 'https://images.unsplash.com/photo-1481627834876-b7833e8f5570?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Digital Marketing Handbook',
                'description': 'Complete guide to modern digital marketing strategies and tools.',
                'price': 39.99,
                'discounted_price': 29.99,
                'category': 'Books',
                'brand': 'Dell',
                'stock': 80,
                'image_url': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Photography Masterclass',
                'description': 'Learn professional photography techniques from industry experts.',
                'price': 59.99,
                'discounted_price': 44.99,
                'category': 'Books',
                'brand': 'Canon',
                'stock': 60,
                'image_url': 'https://images.unsplash.com/photo-1481627834876-b7833e8f5570?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
        ]

        for product_data in products_data:
            try:
                category = Category.objects.get(name=product_data['category'])
                brand = Brand.objects.get(name=product_data['brand'])
                
                product, created = Product.objects.get_or_create(
                    name=product_data['name'],
                    defaults={
                        'description': product_data['description'],
                        'price': product_data['price'],
                        'discounted_price': product_data.get('discounted_price'),
                        'category': category,
                        'brand': brand,
                        'stock': product_data['stock'],
                    }
                )
                
                if created:
                    self.stdout.write(f'✓ Created product: {product.name}')
                    
                    # Download and add product image
                    if 'image_url' in product_data:
                        self.stdout.write(f'  Downloading image for {product.name}...')
                        image_file = self.download_image(
                            product_data['image_url'], 
                            f'{product.name.lower().replace(" ", "_")}.jpg'
                        )
                        
                        if image_file:
                            # Check if image already exists
                            if not ProductImage.objects.filter(product=product).exists():
                                product_image = ProductImage.objects.create(
                                    product=product,
                                    all_text=product.name,
                                )
                                product_image.image.save(
                                    f'{product.name.lower().replace(" ", "_")}.jpg',
                                    image_file,
                                    save=True
                                )
                                self.stdout.write(f'  ✓ Added image for {product.name}')
                            else:
                                self.stdout.write(f'  - Image already exists for {product.name}')
                        else:
                            self.stdout.write(f'  ✗ Failed to download image for {product.name}')
                else:
                    self.stdout.write(f'- Product already exists: {product.name}')
                    
            except Exception as e:
                self.stdout.write(f'✗ Error creating product {product_data["name"]}: {e}')

        self.stdout.write(self.style.SUCCESS('Successfully added more products across all categories and brands!'))
