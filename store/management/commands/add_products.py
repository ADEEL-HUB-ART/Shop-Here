from django.core.management.base import BaseCommand
from Adminsite.models import Category, Brand, Product, ProductImage
from django.core.files.base import ContentFile
import requests
from io import BytesIO
import os

class Command(BaseCommand):
    help = 'Add real products with real images to the store'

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
        self.stdout.write('Adding categories and brands...')
        
        # Create Categories
        categories_data = [
            {'name': 'Electronics', 'description': 'Latest electronic gadgets and devices'},
            {'name': 'Fashion', 'description': 'Trendy clothing and accessories'},
            {'name': 'Home & Garden', 'description': 'Everything for your home and garden'},
            {'name': 'Sports & Fitness', 'description': 'Sports equipment and fitness gear'},
            {'name': 'Books', 'description': 'Books and educational materials'},
            {'name': 'Beauty & Health', 'description': 'Beauty products and health supplements'},
        ]
        
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            if created:
                self.stdout.write(f'✓ Created category: {category.name}')

        # Create Brands
        brands_data = [
            {'name': 'Apple', 'description': 'Premium technology products'},
            {'name': 'Samsung', 'description': 'Innovative electronics'},
            {'name': 'Nike', 'description': 'Athletic wear and footwear'},
            {'name': 'Adidas', 'description': 'Sports and lifestyle brand'},
            {'name': 'Sony', 'description': 'Electronics and entertainment'},
            {'name': 'Dell', 'description': 'Computer technology'},
            {'name': 'HP', 'description': 'Computing and printing solutions'},
            {'name': 'Canon', 'description': 'Imaging and optical products'},
        ]
        
        for brand_data in brands_data:
            brand, created = Brand.objects.get_or_create(
                name=brand_data['name'],
                defaults={'description': brand_data['description']}
            )
            if created:
                self.stdout.write(f'✓ Created brand: {brand.name}')

        self.stdout.write('Adding products with real images...')

        # Real Products Data with Real Image URLs
        products_data = [
            {
                'name': 'iPhone 15 Pro Max',
                'description': 'The most advanced iPhone ever with A17 Pro chip, titanium design, and advanced camera system with 5x telephoto zoom.',
                'price': 1199.00,
                'discounted_price': 1099.00,
                'category': 'Electronics',
                'brand': 'Apple',
                'stock': 25,
                'image_url': 'https://images.unsplash.com/photo-1592750475338-74b7b21085ab?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'MacBook Pro 16-inch',
                'description': 'Supercharged by M3 Pro and M3 Max chips. Up to 22 hours of battery life. Liquid Retina XDR display.',
                'price': 2499.00,
                'category': 'Electronics',
                'brand': 'Apple',
                'stock': 15,
                'image_url': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Samsung Galaxy S24 Ultra',
                'description': 'Galaxy AI is here. Circle to Search, Live Translate, and more. 200MP camera with 100x Space Zoom.',
                'price': 1299.00,
                'discounted_price': 1199.00,
                'category': 'Electronics',
                'brand': 'Samsung',
                'stock': 30,
                'image_url': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Sony WH-1000XM5 Headphones',
                'description': 'Industry-leading noise canceling with new Auto NC Optimizer. Crystal clear hands-free calling.',
                'price': 399.00,
                'discounted_price': 299.00,
                'category': 'Electronics',
                'brand': 'Sony',
                'stock': 50,
                'image_url': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Nike Air Max 270',
                'description': 'Nike\'s biggest heel Air unit yet delivers airy comfort. Engineered mesh upper is lightweight and breathable.',
                'price': 150.00,
                'discounted_price': 120.00,
                'category': 'Fashion',
                'brand': 'Nike',
                'stock': 75,
                'image_url': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Adidas Ultraboost 22',
                'description': 'Made with Primeblue, a high-performance recycled material. BOOST midsole for incredible energy return.',
                'price': 180.00,
                'category': 'Sports & Fitness',
                'brand': 'Adidas',
                'stock': 60,
                'image_url': 'https://images.unsplash.com/photo-1608231387042-66d1773070a5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Dell XPS 13 Laptop',
                'description': '13th Gen Intel Core processors. InfinityEdge display. Premium materials and exceptional build quality.',
                'price': 999.00,
                'discounted_price': 899.00,
                'category': 'Electronics',
                'brand': 'Dell',
                'stock': 20,
                'image_url': 'https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Canon EOS R6 Mark II',
                'description': 'Full-frame mirrorless camera with 24.2MP sensor. Advanced autofocus and 4K video recording.',
                'price': 2499.00,
                'category': 'Electronics',
                'brand': 'Canon',
                'stock': 10,
                'image_url': 'https://images.unsplash.com/photo-1606983340126-99ab4feaa64a?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Apple Watch Series 9',
                'description': 'Advanced health monitoring. Bright Always-On Retina display. Carbon neutral combinations available.',
                'price': 399.00,
                'discounted_price': 349.00,
                'category': 'Electronics',
                'brand': 'Apple',
                'stock': 40,
                'image_url': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Samsung 55" QLED 4K TV',
                'description': 'Quantum Dot technology. 4K AI Upscaling. Smart TV with built-in streaming apps.',
                'price': 799.00,
                'discounted_price': 699.00,
                'category': 'Electronics',
                'brand': 'Samsung',
                'stock': 12,
                'image_url': 'https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Nike Dri-FIT Running Shirt',
                'description': 'Sweat-wicking technology keeps you dry and comfortable. Lightweight and breathable fabric.',
                'price': 35.00,
                'discounted_price': 25.00,
                'category': 'Fashion',
                'brand': 'Nike',
                'stock': 100,
                'image_url': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'HP Pavilion Desktop',
                'description': 'AMD Ryzen 5 processor. 8GB RAM, 256GB SSD. Perfect for everyday computing and productivity.',
                'price': 649.00,
                'category': 'Electronics',
                'brand': 'HP',
                'stock': 18,
                'image_url': 'https://images.unsplash.com/photo-1587831990711-23ca6441447b?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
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
                                    alt_text=product.name,
                                    is_primary=True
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

        self.stdout.write(self.style.SUCCESS('Successfully added all products with real images!'))
        self.stdout.write('You can now visit your store to see the products with real images.')
