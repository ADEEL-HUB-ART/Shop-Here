from django.core.management.base import BaseCommand
from Adminsite.models import PaymentMethod

class Command(BaseCommand):
    help = 'Set up payment methods (Stripe and Cash on Delivery)'

    def handle(self, *args, **options):
        self.stdout.write('Setting up payment methods...')
        
        # Create Stripe payment method
        stripe_method, created = PaymentMethod.objects.get_or_create(
            name='stripe',
            defaults={
                'is_active': True,
                'description': 'Pay securely with your credit or debit card using Stripe.'
            }
        )
        
        if created:
            self.stdout.write(f'✓ Created payment method: {stripe_method.get_name_display()}')
        else:
            self.stdout.write(f'- Payment method already exists: {stripe_method.get_name_display()}')
        
        # Create Cash on Delivery payment method
        cod_method, created = PaymentMethod.objects.get_or_create(
            name='cod',
            defaults={
                'is_active': True,
                'description': 'Pay with cash when your order is delivered to your address.'
            }
        )
        
        if created:
            self.stdout.write(f'✓ Created payment method: {cod_method.get_name_display()}')
        else:
            self.stdout.write(f'- Payment method already exists: {cod_method.get_name_display()}')
        
        self.stdout.write(self.style.SUCCESS('Payment methods setup completed!'))
