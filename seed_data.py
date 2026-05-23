#!/usr/bin/env python
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from store.models import Category, Brand, Product
from decimal import Decimal
import random

def seed_data():
    print("Seeding categories...")
    categories_data = [
        {'name': 'Electronics', 'slug': 'electronics', 'icon': 'bi-laptop', 'description': 'Smartphones, laptops, tablets and more'},
        {'name': 'Fashion', 'slug': 'fashion', 'icon': 'bi-bag', 'description': 'Clothing, footwear and accessories'},
        {'name': 'Grocery', 'slug': 'grocery', 'icon': 'bi-basket2', 'description': 'Daily essentials and packaged foods'},
        {'name': 'Beauty', 'slug': 'beauty', 'icon': 'bi-flower1', 'description': 'Skincare, makeup and personal care'},
        {'name': 'Sports', 'slug': 'sports', 'icon': 'bi-trophy', 'description': 'Sports equipment and fitness gear'},
        {'name': 'Home & Living', 'slug': 'home-living', 'icon': 'bi-house', 'description': 'Furniture, decor and home essentials'},
        {'name': 'Books', 'slug': 'books', 'icon': 'bi-book', 'description': 'Fiction, non-fiction and educational'},
        {'name': 'Toys & Games', 'slug': 'toys-games', 'icon': 'bi-controller', 'description': 'Toys, games and entertainment'},
    ]
    
    categories = {}
    for cat_data in categories_data:
        cat, created = Category.objects.get_or_create(
            slug=cat_data['slug'],
            defaults=cat_data
        )
        categories[cat_data['slug']] = cat
        if created:
            print(f"  Created category: {cat.name}")
    
    print("Seeding brands...")
    brands_data = [
        {'name': 'Apple', 'slug': 'apple'},
        {'name': 'Samsung', 'slug': 'samsung'},
        {'name': 'Nike', 'slug': 'nike'},
        {'name': 'Adidas', 'slug': 'adidas'},
        {'name': 'Sony', 'slug': 'sony'},
        {'name': 'LG', 'slug': 'lg'},
        {'name': 'Puma', 'slug': 'puma'},
        {'name': 'HP', 'slug': 'hp'},
        {'name': 'Dell', 'slug': 'dell'},
        {'name': 'Loreal', 'slug': 'loreal'},
    ]
    
    brands = {}
    for brand_data in brands_data:
        brand, created = Brand.objects.get_or_create(
            slug=brand_data['slug'],
            defaults=brand_data
        )
        brands[brand_data['slug']] = brand
        if created:
            print(f"  Created brand: {brand.name}")
    
    print("Seeding products...")
    products_data = [
        {'name': 'iPhone 15 Pro Max', 'slug': 'iphone-15-pro-max', 'category': 'electronics', 'brand': 'apple', 'price': 1199, 'original_price': 1299, 'stock': 50, 'is_featured': True, 'image': 'iphone.jpeg'},
        {'name': 'Samsung Galaxy S24 Ultra', 'slug': 'samsung-galaxy-s24-ultra', 'category': 'electronics', 'brand': 'samsung', 'price': 1299, 'original_price': 1399, 'stock': 45, 'is_featured': True, 'image': 'https://images.samsung.com/is/image/samsung/p6pim/levant/2401/gallery/levant-galaxy-s24-ultra-sm-s928-sm-s928bzgcmea-539523688'},
        {'name': 'MacBook Pro 16"', 'slug': 'macbook-pro-16', 'category': 'electronics', 'brand': 'apple', 'price': 2499, 'original_price': 2699, 'stock': 30, 'is_featured': True, 'image': 'https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/mbp16-spacegray-select-202301?wid=400&hei=400&fmt=jpeg'},
        {'name': 'Sony WH-1000XM5 Headphones', 'slug': 'sony-wh-1000xm5', 'category': 'electronics', 'brand': 'sony', 'price': 349, 'original_price': 399, 'stock': 100, 'is_featured': True, 'image': 'https://m.media-amazon.com/images/I/61+btxzpfDL._AC_SL1500_.jpg'},
        {'name': 'Nike Air Max 270', 'slug': 'nike-air-max-270', 'category': 'fashion', 'brand': 'nike', 'price': 150, 'original_price': 180, 'stock': 80, 'is_featured': True, 'image': 'https://static.nike.com/a/images/t_PDP_1280_v1/f_auto,q_auto:eco/skwgyqrbfzhu6ez7lsuy/air-max-270-shoes-V4DfZQ.png'},
        {'name': 'Adidas Ultraboost 22', 'slug': 'adidas-ultraboost-22', 'category': 'fashion', 'brand': 'adidas', 'price': 180, 'original_price': 220, 'stock': 60, 'is_featured': True, 'image': 'https://assets.adidas.com/images/h_840,f_auto,q_auto,fl_lossy,c_fill,g_auto/fbaf991a78bc4896a3e9ad7800abcec6_9366/Ultraboost_22_Shoes_Black_GZ0127_01_standard.jpg'},
        {'name': 'Nike Dri-FIT T-Shirt', 'slug': 'nike-dri-fit-tshirt', 'category': 'fashion', 'brand': 'nike', 'price': 35, 'original_price': 45, 'stock': 200, 'is_featured': False, 'image': 'https://static.nike.com/a/images/t_PDP_1280_v1/f_auto,q_auto:eco/7f8a2a5c-8e0c-4e9a-8c7d-7e9a7c8e0c4e/dri-fit-mens-fitness-t-shirt.png'},
        {'name': 'Puma Sports Jacket', 'slug': 'puma-sports-jacket', 'category': 'fashion', 'brand': 'puma', 'price': 89, 'original_price': 120, 'stock': 75, 'is_featured': False, 'image': 'https://images.puma.com/image/upload/f_auto,q_auto,b_rgb:fafafa,w_750,h_750/global/672019/01/fnd/IND/fmt/png'},
        {'name': 'Organic Honey 500g', 'slug': 'organic-honey-500g', 'category': 'grocery', 'brand': None, 'price': 12.99, 'original_price': 15.99, 'stock': 150, 'is_featured': False, 'image': 'https://m.media-amazon.com/images/I/71zZeGYs3NL._AC_SL1500_.jpg'},
        {'name': 'Extra Virgin Olive Oil 1L', 'slug': 'olive-oil-1l', 'category': 'grocery', 'brand': None, 'price': 18.99, 'original_price': 22.99, 'stock': 100, 'is_featured': False, 'image': 'https://m.media-amazon.com/images/I/71ZB8M5j-YL._AC_SL1500_.jpg'},
        {'name': 'Loreal Revitalift Serum', 'slug': 'loreal-revitalift-serum', 'category': 'beauty', 'brand': 'loreal', 'price': 29.99, 'original_price': 39.99, 'stock': 120, 'is_featured': True, 'image': 'https://m.media-amazon.com/images/I/61QYlVh8zVL._AC_SL1000_.jpg'},
        {'name': 'Vitamin C Face Cream', 'slug': 'vitamin-c-face-cream', 'category': 'beauty', 'brand': None, 'price': 24.99, 'original_price': 34.99, 'stock': 90, 'is_featured': False, 'image': 'https://m.media-amazon.com/images/I/71Dz9dKMqVL._AC_SL1500_.jpg'},
        {'name': 'Yoga Mat Premium', 'slug': 'yoga-mat-premium', 'category': 'sports', 'brand': None, 'price': 49.99, 'original_price': 69.99, 'stock': 80, 'is_featured': True, 'image': 'https://m.media-amazon.com/images/I/71TDCjjG8jL._AC_SL1500_.jpg'},
        {'name': 'Dumbbells Set 20kg', 'slug': 'dumbbells-set-20kg', 'category': 'sports', 'brand': None, 'price': 89.99, 'original_price': 119.99, 'stock': 40, 'is_featured': False, 'image': 'https://m.media-amazon.com/images/I/61L4j5N4NHL._AC_SL1500_.jpg'},
        {'name': 'Modern Table Lamp', 'slug': 'modern-table-lamp', 'category': 'home-living', 'brand': None, 'price': 59.99, 'original_price': 79.99, 'stock': 60, 'is_featured': False, 'image': 'https://m.media-amazon.com/images/I/61QhZpQ8KGL._AC_SL1500_.jpg'},
        {'name': 'Cozy Throw Blanket', 'slug': 'cozy-throw-blanket', 'category': 'home-living', 'brand': None, 'price': 39.99, 'original_price': 54.99, 'stock': 100, 'is_featured': True, 'image': 'https://m.media-amazon.com/images/I/91wUL7u1kxL._AC_SL1500_.jpg'},
        {'name': 'Atomic Habits Book', 'slug': 'atomic-habits-book', 'category': 'books', 'brand': None, 'price': 16.99, 'original_price': 24.99, 'stock': 200, 'is_featured': True, 'image': 'https://m.media-amazon.com/images/I/81wgcld4wxL._AC_SL1500_.jpg'},
        {'name': 'The Psychology of Money', 'slug': 'psychology-of-money', 'category': 'books', 'brand': None, 'price': 14.99, 'original_price': 19.99, 'stock': 180, 'is_featured': False, 'image': 'https://m.media-amazon.com/images/I/71g2ednj0JL._AC_SL1500_.jpg'},
        {'name': 'LEGO Creator Set', 'slug': 'lego-creator-set', 'category': 'toys-games', 'brand': None, 'price': 79.99, 'original_price': 99.99, 'stock': 50, 'is_featured': True, 'image': 'https://m.media-amazon.com/images/I/81nkMzF4uCL._AC_SL1500_.jpg'},
        {'name': 'Remote Control Car', 'slug': 'remote-control-car', 'category': 'toys-games', 'brand': None, 'price': 44.99, 'original_price': 59.99, 'stock': 70, 'is_featured': False, 'image': 'https://m.media-amazon.com/images/I/71wYhV7NCQL._AC_SL1500_.jpg'},
    ]
    
    for i, prod_data in enumerate(products_data):
        category = categories.get(prod_data['category'])
        brand = brands.get(prod_data['brand']) if prod_data['brand'] else None
        
        product, created = Product.objects.get_or_create(
            slug=prod_data['slug'],
            defaults={
                'name': prod_data['name'],
                'description': f"High quality {prod_data['name']}. Perfect for your needs. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.",
                'price': Decimal(str(prod_data['price'])),
                'original_price': Decimal(str(prod_data['original_price'])) if prod_data.get('original_price') else None,
                'category': category,
                'brand': brand,
                'image': prod_data.get('image', f'https://picsum.photos/seed/{prod_data["slug"]}/400'),
                'stock': prod_data['stock'],
                'sku': f'SKU-{1000 + i}',
                'is_active': True,
                'is_featured': prod_data.get('is_featured', False),
            }
        )
        if created:
            print(f"  Created product: {product.name}")
    
    print("Seeding complete!")

if __name__ == '__main__':
    seed_data()
