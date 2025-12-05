# Stripe Setup Instructions

## Get Your Stripe API Keys

1. **Go to Stripe Dashboard:**
   - Visit: https://dashboard.stripe.com/
   - Sign up for a free account if you don't have one

2. **Get Your Test API Keys:**
   - Go to "Developers" → "API keys"
   - Copy your **Publishable key** (starts with `pk_test_`)
   - Copy your **Secret key** (starts with `sk_test_`)

3. **Update Settings:**
   - Open: `ECOMMERCESHOPINGS/settings.py`
   - Replace the placeholder keys:
   ```python
   STRIPE_PUBLIC_KEY = 'pk_test_YOUR_ACTUAL_KEY_HERE'
   STRIPE_SECRET_KEY = 'sk_test_YOUR_ACTUAL_KEY_HERE'
   ```

## Test Card Numbers

Use these test cards for testing payments:

**✅ Successful Payment:**
- Card: `4242 4242 4242 4242`
- Expiry: Any future date (e.g., `12/25`)
- CVC: Any 3 digits (e.g., `123`)

**❌ Declined Payment:**
- Card: `4000 0000 0000 0002`
- Expiry: Any future date
- CVC: Any 3 digits

## Important Notes

- ⚠️ Never use real card details in test mode
- 🔒 Keep your secret key private
- 💰 Test mode doesn't charge real money
- 🚀 Switch to live keys only when ready for production

## Current Status

The placeholder keys are set up. Replace them with your actual Stripe test keys to enable payments.
