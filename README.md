# 🛍️ ShopPro - Professional E-commerce Store

A modern, professional e-commerce website built with Django.

## 🚀 Quick Start

1. **Navigate to project directory:**
   ```bash
   cd "/home/workspace/other folders/All Files/ECOMMERCESHOPINGS"
   ```

2. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Create admin user (optional):**
   ```bash
   python manage.py createsuperuser
   ```

4. **Start the server:**
   ```bash
   python manage.py runserver
   ```

5. **Visit your store:**
   - **Homepage**: http://127.0.0.1:8000/
   - **Products**: http://127.0.0.1:8000/products/
   - **Admin Panel**: http://127.0.0.1:8000/admin-panel/dash/
   - **Django Admin**: http://127.0.0.1:8000/admin/

## ✨ Features

- **Professional Homepage** with hero section and product showcase
- **Product Listing** with search functionality
- **User Authentication** (Sign In / Sign Up)
- **Responsive Design** - works on all devices
- **Admin Dashboard** for managing products and orders
- **Shopping Interface** ready for cart and checkout

## 🎯 What's Included

- Modern Bootstrap 5 design
- User registration and login system
- Product catalog with categories and brands
- Professional navigation with search
- Admin panel for product management
- Responsive mobile-friendly interface

## 📱 Pages Available

- **Home** (`/`) - Main landing page with featured products
- **Products** (`/products/`) - Product listing with search
- **Sign In** (`/login/`) - User login page
- **Sign Up** (`/register/`) - User registration page
- **Admin Panel** (`/admin-panel/dash/`) - Custom admin dashboard

## 🛠️ Adding Products

1. Go to Django Admin: http://127.0.0.1:8000/admin/
2. Login with your superuser account
3. Add Categories, Brands, and Products
4. Upload product images
5. Products will appear on the homepage and products page

## 🎨 Customization

- Edit templates in `store/templates/store/`
- Modify styles in the template files
- Add new features in `store/views.py`
- Update models in `Adminsite/models.py`

Ready to run with just `python manage.py runserver`! 🚀
