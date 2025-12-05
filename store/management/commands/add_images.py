from django.core.management.base import BaseCommand
from Adminsite.models import Product, ProductImage
from django.core.files.base import ContentFile
import requests

class Command(BaseCommand):
    help = 'Add real images to existing products'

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
        self.stdout.write('Adding real images to products...')

        # Product images mapping
        product_images = {
            'iPhone 15 Pro Max': 'https://images.unsplash.com/photo-1592750475338-74b7b21085ab?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'MacBook Pro 16-inch': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'Samsung Galaxy S24 Ultra': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'Sony WH-1000XM5 Headphones': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'Nike Air Max 270': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'Adidas Ultraboost 22': 'https://images.unsplash.com/photo-1608231387042-66d1773070a5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'Dell XPS 13 Laptop': 'https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'Canon EOS R6 Mark II': 'https://images.unsplash.com/photo-1606983340126-99ab4feaa64a?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'Apple Watch Series 9': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'Samsung 55" QLED 4K TV': 'https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'Nike Dri-FIT Running Shirt': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'HP Pavilion Desktop': 'https://images.unsplash.com/photo-1587831990711-23ca6441447b?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
        }

        for product_name, image_url in product_images.items():
            try:
                product = Product.objects.get(name=product_name)
                
                # Check if product already has images
                if ProductImage.objects.filter(product=product).exists():
                    self.stdout.write(f'- {product_name} already has images')
                    continue
                
                self.stdout.write(f'Downloading image for {product_name}...')
                image_file = self.download_image(
                    image_url, 
                    f'{product_name.lower().replace(" ", "_").replace('"', "")}.jpg'
                )
                
                if image_file:
                    product_image = ProductImage.objects.create(
                        product=product,
                        all_text=product_name
                    )
                    product_image.image.save(
                        f'{product_name.lower().replace(" ", "_").replace('"', "")}.jpg',
                        image_file,
                        save=True
                    )
                    self.stdout.write(f'✓ Added image for {product_name}')
                else:
                    self.stdout.write(f'✗ Failed to download image for {product_name}')
                    
            except Product.DoesNotExist:
                self.stdout.write(f'✗ Product not found: {product_name}')
            except Exception as e:
                self.stdout.write(f'✗ Error adding image for {product_name}: {e}')

        self.stdout.write(self.style.SUCCESS('Successfully added real images to products!'))
        self.stdout.write('Visit your store to see the products with real images.')
