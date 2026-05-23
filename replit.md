# ShopMart E-Commerce Platform

## Overview
A comprehensive e-commerce website built with Django and HTML templates, featuring a shopping experience comparable to Flipkart, Amazon, and Meesho.

## Technology Stack
- **Backend**: Django 5.x with Python
- **Database**: PostgreSQL
- **Frontend**: HTML templates with Bootstrap 5, Bootstrap Icons
- **Authentication**: Django built-in auth
- **Styling**: CSS with custom variables and Bootstrap

## Features
- Multiple product categories (Electronics, Fashion, Grocery, Beauty, Sports, Home & Living, Books, Toys & Games)
- Shopping cart with session-based storage for guests
- Wishlist functionality (requires login)
- User authentication (register, login, logout)
- Checkout with multiple payment options (COD, Card, UPI)
- Order tracking and history
- Product reviews and ratings
- Address management
- Return request system
- AI-powered chatbot (requires OpenAI API key)
- Advanced filtering and search
- Responsive design for mobile and desktop

## Project Structure
```
/
├── ecommerce/          # Django project settings
│   ├── settings.py     # Configuration
│   ├── urls.py         # Main URL routing
│   └── wsgi.py         # WSGI application
├── store/              # Main app
│   ├── models.py       # Data models
│   ├── views.py        # View functions
│   ├── urls.py         # App URL routing
│   ├── forms.py        # Form classes
│   └── admin.py        # Admin configuration
├── templates/          # HTML templates
│   ├── base.html       # Base template
│   └── store/          # Store templates
├── static/             # Static files
├── manage.py           # Django management script
└── seed_data.py        # Database seeding script
```

## Running the Application
```bash
python manage.py runserver 0.0.0.0:5000
```

## Environment Variables
- `DATABASE_URL`: PostgreSQL connection string (auto-configured)
- `OPENAI_API_KEY`: For AI chatbot functionality (optional)
- `SESSION_SECRET`: For session security

## Database Models
- **Category**: Product categories with hierarchy support
- **Brand**: Product brands
- **Product**: Products with variants, images, specifications
- **Review**: Product reviews with ratings
- **Cart/CartItem**: Shopping cart
- **Wishlist**: User wishlists
- **Order/OrderItem**: Order management
- **Address**: User shipping addresses
- **ReturnRequest**: Return/refund requests
- **Coupon**: Discount coupons
- **UserProfile**: Extended user information

## Recent Changes
- December 2024: Initial build with Django + HTML templates
- Implemented full e-commerce flow from browsing to checkout
- Added AI chatbot integration (requires API key)
- Created responsive design with Bootstrap 5
