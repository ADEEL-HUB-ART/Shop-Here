# Stripe Configuration
# Add these to your main settings.py file

# Stripe API Keys (Replace with your actual keys)
STRIPE_PUBLIC_KEY = 'pk_test_51234567890abcdef...'  # Your Stripe publishable key
STRIPE_SECRET_KEY = 'sk_test_51234567890abcdef...'  # Your Stripe secret key
STRIPE_WEBHOOK_SECRET = 'whsec_1234567890abcdef...'  # Your webhook endpoint secret

# Add stripe to INSTALLED_APPS if needed
# INSTALLED_APPS = [
#     ...
#     'stripe',
#     ...
# ]
