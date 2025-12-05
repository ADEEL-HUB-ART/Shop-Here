# E-Commerce Payment System Setup

## Overview
This e-commerce system now supports two payment methods:
1. **Stripe** - Credit/Debit card payments
2. **Cash on Delivery (COD)** - Pay when the order is delivered

## What's Been Added

### 1. Enhanced Product Catalog
- Added 25+ new products across all categories (Electronics, Fashion, Sports & Fitness, Home & Garden, Beauty & Health, Books)
- Products distributed across all brands (Apple, Samsung, Nike, Adidas, Sony, Dell, HP, Canon)
- Real product images downloaded from Unsplash
- Proper pricing with discounted prices where applicable

### 2. Payment Models
- **PaymentMethod**: Stores available payment options
- **Payment**: Tracks payment transactions and status
- **ShippingAddress**: Stores delivery information for orders

### 3. Payment Views & Templates
- **Checkout page**: Complete checkout form with payment method selection
- **Payment processing**: Handles both Stripe and COD payments
- **Order success page**: Displays order confirmation and details
- **Cart functionality**: Add, remove, update cart items

### 4. Stripe Integration
- Secure card payment processing
- Webhook handling for payment confirmations
- Real-time payment status updates

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Stripe (Required for card payments)
1. Create a Stripe account at https://stripe.com
2. Get your API keys from the Stripe dashboard
3. Add the following to your `settings.py`:

```python
# Stripe Configuration
STRIPE_PUBLIC_KEY = 'pk_test_your_publishable_key_here'
STRIPE_SECRET_KEY = 'sk_test_your_secret_key_here'
STRIPE_WEBHOOK_SECRET = 'whsec_your_webhook_secret_here'
```

### 3. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Set Up Payment Methods
```bash
python manage.py setup_payments
```

### 5. Add More Products
```bash
python manage.py add_more_products
```

### 6. Update URLs
Add the payment URLs to your main `urls.py`:

```python
from django.urls import path, include

urlpatterns = [
    # ... your existing URLs
    path('store/', include('store.payment_urls')),
    path('store/cart/', include('store.cart_urls')),  # You'll need to create this
]
```

## Features

### Payment Methods

#### Stripe Payment
- Secure credit/debit card processing
- Real-time payment validation
- Automatic payment confirmation via webhooks
- Support for all major card types

#### Cash on Delivery
- No upfront payment required
- Payment collected upon delivery
- Suitable for customers who prefer cash transactions
- Order is marked as "processing" immediately

### Order Management
- Complete order tracking
- Payment status monitoring
- Shipping address management
- Order history for customers

### Cart Functionality
- Session-based cart storage
- Add/remove/update cart items
- Real-time cart total calculation
- Persistent cart across sessions

## Database Schema

### New Models Added:
1. **PaymentMethod** - Available payment options
2. **Payment** - Payment transaction records
3. **ShippingAddress** - Delivery address information

### Enhanced Models:
- **Product** - Now has more comprehensive product data
- **Order** - Enhanced with payment and shipping relationships

## Security Features
- CSRF protection on all forms
- Secure Stripe payment processing
- Input validation and sanitization
- Session-based cart security

## Testing

### Test Stripe Payments
Use Stripe's test card numbers:
- **Success**: 4242 4242 4242 4242
- **Decline**: 4000 0000 0000 0002
- **Insufficient funds**: 4000 0000 0000 9995

### Test COD
- Select "Cash on Delivery" during checkout
- Order will be created with "pending" payment status
- No card information required

## Production Deployment

### Stripe Configuration
1. Replace test keys with live keys
2. Set up webhook endpoints in Stripe dashboard
3. Configure proper SSL certificates
4. Test payment flows thoroughly

### Security Checklist
- [ ] Use HTTPS in production
- [ ] Set proper CSRF settings
- [ ] Configure secure session settings
- [ ] Set up proper logging for payments
- [ ] Implement rate limiting for payment endpoints

## Troubleshooting

### Common Issues
1. **Stripe payments failing**: Check API keys and webhook configuration
2. **Images not loading**: Ensure MEDIA_URL and MEDIA_ROOT are configured
3. **Cart not persisting**: Check session configuration
4. **Payment webhook errors**: Verify webhook secret and endpoint URL

### Debug Mode
Enable Django debug mode to see detailed error messages during development.

## Next Steps
1. Add email notifications for order confirmations
2. Implement order tracking system
3. Add inventory management
4. Create admin dashboard for order management
5. Add more payment methods (PayPal, Apple Pay, etc.)

## Support
For issues with this payment system, check the Django logs and Stripe dashboard for detailed error information.
