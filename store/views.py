from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q, Avg, Count
from django.core.paginator import Paginator
from django.views.decorators.http import require_POST
from django.utils import timezone
from decimal import Decimal
import json
import random
import string
import os

from .models import (
    Category, Brand, Product, Review, Cart, CartItem,
    Wishlist, Order, OrderItem, OrderTracking, Address,
    ReturnRequest, Coupon, UserProfile
)
from .forms import (
    CustomUserCreationForm, CustomAuthenticationForm, ReviewForm,
    AddressForm, ReturnRequestForm, ProfileForm, CheckoutForm
)


def get_or_create_cart(request):
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
        if not request.session.session_key:
            request.session.create()
        old_cart = Cart.objects.filter(session_id=request.session.session_key).first()
        if old_cart and old_cart != cart:
            for item in old_cart.items.all():
                existing = cart.items.filter(product=item.product, variant=item.variant).first()
                if existing:
                    existing.quantity += item.quantity
                    existing.save()
                else:
                    item.cart = cart
                    item.save()
            old_cart.delete()
        return cart
    else:
        if not request.session.session_key:
            request.session.create()
        cart, created = Cart.objects.get_or_create(session_id=request.session.session_key)
        return cart


def home(request):
    featured_products = Product.objects.filter(is_active=True, is_featured=True)[:12]
    categories = Category.objects.filter(is_active=True, parent__isnull=True)[:8]
    new_arrivals = Product.objects.filter(is_active=True).order_by('-created_at')[:8]
    deals = Product.objects.filter(is_active=True, original_price__isnull=False).exclude(original_price=0)[:8]
    
    context = {
        'featured_products': featured_products,
        'categories': categories,
        'new_arrivals': new_arrivals,
        'deals': deals,
    }
    return render(request, 'store/home.html', context)


def product_list(request):
    products = Product.objects.filter(is_active=True)
    categories = Category.objects.filter(is_active=True)
    brands = Brand.objects.filter(is_active=True)
    
    category_slug = request.GET.get('category')
    brand_slug = request.GET.get('brand')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    rating = request.GET.get('rating')
    sort = request.GET.get('sort', 'newest')
    in_stock = request.GET.get('in_stock')
    
    if category_slug:
        products = products.filter(category__slug=category_slug)
    if brand_slug:
        products = products.filter(brand__slug=brand_slug)
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)
    if rating:
        products = products.annotate(avg_rating=Avg('reviews__rating')).filter(avg_rating__gte=rating)
    if in_stock:
        products = products.filter(stock__gt=0)
    
    if sort == 'price_low':
        products = products.order_by('price')
    elif sort == 'price_high':
        products = products.order_by('-price')
    elif sort == 'popular':
        products = products.annotate(review_count=Count('reviews')).order_by('-review_count')
    elif sort == 'rating':
        products = products.annotate(avg_rating=Avg('reviews__rating')).order_by('-avg_rating')
    else:
        products = products.order_by('-created_at')
    
    paginator = Paginator(products, 20)
    page = request.GET.get('page', 1)
    products = paginator.get_page(page)
    
    wishlist_ids = []
    if request.user.is_authenticated:
        wishlist_ids = list(Wishlist.objects.filter(user=request.user).values_list('product_id', flat=True))
    
    context = {
        'products': products,
        'categories': categories,
        'brands': brands,
        'wishlist_ids': wishlist_ids,
        'current_category': category_slug,
        'current_brand': brand_slug,
        'current_sort': sort,
    }
    return render(request, 'store/product_list.html', context)


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    reviews = product.reviews.all()[:10]
    related_products = Product.objects.filter(
        category=product.category, is_active=True
    ).exclude(id=product.id)[:6]
    
    in_wishlist = False
    if request.user.is_authenticated:
        in_wishlist = Wishlist.objects.filter(user=request.user, product=product).exists()
    
    rating_distribution = {}
    for i in range(1, 6):
        count = product.reviews.filter(rating=i).count()
        rating_distribution[i] = count
    
    context = {
        'product': product,
        'reviews': reviews,
        'related_products': related_products,
        'in_wishlist': in_wishlist,
        'rating_distribution': rating_distribution,
        'review_form': ReviewForm(),
    }
    return render(request, 'store/product_detail.html', context)


def category_products(request, slug):
    category = get_object_or_404(Category, slug=slug, is_active=True)
    products = Product.objects.filter(category=category, is_active=True)
    
    sort = request.GET.get('sort', 'newest')
    if sort == 'price_low':
        products = products.order_by('price')
    elif sort == 'price_high':
        products = products.order_by('-price')
    else:
        products = products.order_by('-created_at')
    
    paginator = Paginator(products, 20)
    page = request.GET.get('page', 1)
    products = paginator.get_page(page)
    
    context = {
        'category': category,
        'products': products,
        'current_sort': sort,
    }
    return render(request, 'store/category_products.html', context)


def search(request):
    query = request.GET.get('q', '')
    products = Product.objects.filter(is_active=True)
    
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(category__name__icontains=query) |
            Q(brand__name__icontains=query)
        )
    
    paginator = Paginator(products, 20)
    page = request.GET.get('page', 1)
    products = paginator.get_page(page)
    
    context = {
        'products': products,
        'query': query,
    }
    return render(request, 'store/search.html', context)


def cart_view(request):
    cart = get_or_create_cart(request)
    context = {
        'cart': cart,
    }
    return render(request, 'store/cart.html', context)


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True)
    cart = get_or_create_cart(request)
    quantity = int(request.POST.get('quantity', 1))
    
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': quantity}
    )
    
    if not created:
        cart_item.quantity += quantity
        cart_item.save()
    
    messages.success(request, f'{product.name} added to cart!')
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_count': cart.item_count,
            'message': f'{product.name} added to cart!'
        })
    
    return redirect('store:cart')


@require_POST
def update_cart_item(request, item_id):
    cart = get_or_create_cart(request)
    item = get_object_or_404(CartItem, id=item_id, cart=cart)
    quantity = int(request.POST.get('quantity', 1))
    
    if quantity > 0:
        item.quantity = quantity
        item.save()
    else:
        item.delete()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_total': float(cart.total),
            'cart_count': cart.item_count,
            'item_subtotal': float(item.subtotal) if quantity > 0 else 0,
        })
    
    return redirect('store:cart')


def remove_from_cart(request, item_id):
    cart = get_or_create_cart(request)
    item = get_object_or_404(CartItem, id=item_id, cart=cart)
    item.delete()
    messages.success(request, 'Item removed from cart.')
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_total': float(cart.total),
            'cart_count': cart.item_count,
        })
    
    return redirect('store:cart')


@login_required
def wishlist(request):
    items = Wishlist.objects.filter(user=request.user).select_related('product')
    context = {'items': items}
    return render(request, 'store/wishlist.html', context)


@login_required
def add_to_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True)
    Wishlist.objects.get_or_create(user=request.user, product=product)
    messages.success(request, f'{product.name} added to wishlist!')
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True, 'message': 'Added to wishlist!'})
    
    return redirect(request.META.get('HTTP_REFERER', 'store:home'))


@login_required
def remove_from_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    Wishlist.objects.filter(user=request.user, product=product).delete()
    messages.success(request, 'Item removed from wishlist.')
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True})
    
    return redirect('store:wishlist')


@login_required
def checkout(request):
    cart = get_or_create_cart(request)
    if not cart.items.exists():
        messages.error(request, 'Your cart is empty.')
        return redirect('store:cart')
    
    addresses = Address.objects.filter(user=request.user)
    default_address = addresses.filter(is_default=True).first() or addresses.first()
    
    context = {
        'cart': cart,
        'addresses': addresses,
        'default_address': default_address,
        'address_form': AddressForm(),
    }
    return render(request, 'store/checkout.html', context)


@login_required
def checkout_address(request):
    if request.method == 'POST':
        form = AddressForm(request.POST)
        if form.is_valid():
            address = form.save(commit=False)
            address.user = request.user
            if address.is_default:
                Address.objects.filter(user=request.user).update(is_default=False)
            address.save()
            messages.success(request, 'Address saved!')
            return redirect('store:checkout')
    return redirect('store:checkout')


@login_required
def checkout_payment(request):
    cart = get_or_create_cart(request)
    address_id = request.POST.get('address_id') or request.session.get('checkout_address_id')
    
    if not address_id:
        messages.error(request, 'Please select a shipping address.')
        return redirect('store:checkout')
    
    request.session['checkout_address_id'] = address_id
    address = get_object_or_404(Address, id=address_id, user=request.user)
    
    context = {
        'cart': cart,
        'address': address,
        'form': CheckoutForm(),
    }
    return render(request, 'store/checkout_payment.html', context)


@login_required
def checkout_confirm(request):
    if request.method != 'POST':
        return redirect('store:checkout')
    
    cart = get_or_create_cart(request)
    if not cart.items.exists():
        messages.error(request, 'Your cart is empty.')
        return redirect('store:cart')
    
    address_id = request.session.get('checkout_address_id')
    if not address_id:
        messages.error(request, 'Please select a shipping address.')
        return redirect('store:checkout')
    
    address = get_object_or_404(Address, id=address_id, user=request.user)
    payment_method = request.POST.get('payment_method', 'cod')
    notes = request.POST.get('notes', '')
    
    order_number = ''.join(random.choices(string.ascii_uppercase + string.digits, k=12))
    
    subtotal = cart.total
    shipping_cost = Decimal('0') if subtotal > 500 else Decimal('49.99')
    tax = subtotal * Decimal('0.18')
    total = subtotal + shipping_cost + tax
    
    order = Order.objects.create(
        user=request.user,
        order_number=order_number,
        shipping_address=address,
        payment_method=payment_method,
        subtotal=subtotal,
        shipping_cost=shipping_cost,
        tax=tax,
        total=total,
        notes=notes,
        status='confirmed',
        payment_status='paid' if payment_method != 'cod' else 'pending',
    )
    
    for item in cart.items.all():
        OrderItem.objects.create(
            order=order,
            product=item.product,
            product_name=item.product.name,
            product_image=item.product.image,
            quantity=item.quantity,
            price=item.product.price,
            subtotal=item.subtotal,
        )
        item.product.stock -= item.quantity
        item.product.save()
    
    OrderTracking.objects.create(
        order=order,
        status='confirmed',
        description='Order has been confirmed and is being processed.'
    )
    
    cart.items.all().delete()
    
    del request.session['checkout_address_id']
    
    return redirect('store:order_success', order_number=order_number)


@login_required
def order_success(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    context = {'order': order}
    return render(request, 'store/order_success.html', context)


@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user)
    context = {'orders': orders}
    return render(request, 'store/order_list.html', context)


@login_required
def order_detail(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    context = {'order': order}
    return render(request, 'store/order_detail.html', context)


@login_required
def track_order(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    tracking = order.tracking_history.all()
    context = {
        'order': order,
        'tracking': tracking,
    }
    return render(request, 'store/track_order.html', context)


@login_required
def cancel_order(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    
    if order.status in ['pending', 'confirmed', 'processing']:
        order.status = 'cancelled'
        order.save()
        
        for item in order.items.all():
            if item.product:
                item.product.stock += item.quantity
                item.product.save()
        
        OrderTracking.objects.create(
            order=order,
            status='cancelled',
            description='Order has been cancelled by customer.'
        )
        
        messages.success(request, 'Order has been cancelled.')
    else:
        messages.error(request, 'This order cannot be cancelled.')
    
    return redirect('store:order_detail', order_number=order_number)


@login_required
def return_request(request, order_item_id):
    order_item = get_object_or_404(OrderItem, id=order_item_id, order__user=request.user)
    
    if order_item.order.status != 'delivered':
        messages.error(request, 'Returns are only available for delivered orders.')
        return redirect('store:order_detail', order_number=order_item.order.order_number)
    
    if request.method == 'POST':
        form = ReturnRequestForm(request.POST)
        if form.is_valid():
            return_req = form.save(commit=False)
            return_req.order_item = order_item
            return_req.user = request.user
            return_req.refund_amount = order_item.subtotal
            return_req.save()
            messages.success(request, 'Return request submitted successfully.')
            return redirect('store:order_detail', order_number=order_item.order.order_number)
    else:
        form = ReturnRequestForm()
    
    context = {
        'order_item': order_item,
        'form': form,
    }
    return render(request, 'store/return_request.html', context)


@login_required
@require_POST
def add_review(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True)
    
    if Review.objects.filter(product=product, user=request.user).exists():
        messages.error(request, 'You have already reviewed this product.')
        return redirect('store:product_detail', slug=product.slug)
    
    form = ReviewForm(request.POST)
    if form.is_valid():
        review = form.save(commit=False)
        review.product = product
        review.user = request.user
        
        has_purchased = OrderItem.objects.filter(
            order__user=request.user,
            product=product,
            order__status='delivered'
        ).exists()
        review.is_verified = has_purchased
        review.save()
        
        messages.success(request, 'Thank you for your review!')
    else:
        messages.error(request, 'Please correct the errors below.')
    
    return redirect('store:product_detail', slug=product.slug)


@login_required
def account_dashboard(request):
    recent_orders = Order.objects.filter(user=request.user)[:5]
    wishlist_count = Wishlist.objects.filter(user=request.user).count()
    address_count = Address.objects.filter(user=request.user).count()
    
    context = {
        'recent_orders': recent_orders,
        'wishlist_count': wishlist_count,
        'address_count': address_count,
    }
    return render(request, 'store/account_dashboard.html', context)


@login_required
def profile(request):
    try:
        user_profile = request.user.profile
    except UserProfile.DoesNotExist:
        user_profile = UserProfile.objects.create(user=request.user)
    
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=user_profile)
        if form.is_valid():
            request.user.first_name = form.cleaned_data['first_name']
            request.user.last_name = form.cleaned_data['last_name']
            request.user.email = form.cleaned_data['email']
            request.user.save()
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('store:profile')
    else:
        form = ProfileForm(instance=user_profile, initial={
            'first_name': request.user.first_name,
            'last_name': request.user.last_name,
            'email': request.user.email,
        })
    
    context = {'form': form}
    return render(request, 'store/profile.html', context)


@login_required
def address_list(request):
    addresses = Address.objects.filter(user=request.user)
    context = {'addresses': addresses}
    return render(request, 'store/address_list.html', context)


@login_required
def add_address(request):
    if request.method == 'POST':
        form = AddressForm(request.POST)
        if form.is_valid():
            address = form.save(commit=False)
            address.user = request.user
            if address.is_default:
                Address.objects.filter(user=request.user).update(is_default=False)
            address.save()
            messages.success(request, 'Address added successfully!')
            return redirect('store:address_list')
    else:
        form = AddressForm()
    
    context = {'form': form, 'title': 'Add Address'}
    return render(request, 'store/address_form.html', context)


@login_required
def edit_address(request, address_id):
    address = get_object_or_404(Address, id=address_id, user=request.user)
    
    if request.method == 'POST':
        form = AddressForm(request.POST, instance=address)
        if form.is_valid():
            if form.cleaned_data['is_default']:
                Address.objects.filter(user=request.user).update(is_default=False)
            form.save()
            messages.success(request, 'Address updated successfully!')
            return redirect('store:address_list')
    else:
        form = AddressForm(instance=address)
    
    context = {'form': form, 'title': 'Edit Address'}
    return render(request, 'store/address_form.html', context)


@login_required
def delete_address(request, address_id):
    address = get_object_or_404(Address, id=address_id, user=request.user)
    address.delete()
    messages.success(request, 'Address deleted successfully!')
    return redirect('store:address_list')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('store:home')
    
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            next_url = request.GET.get('next', 'store:home')
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect(next_url)
    else:
        form = CustomAuthenticationForm()
    
    context = {'form': form}
    return render(request, 'store/login.html', context)


def register_view(request):
    if request.user.is_authenticated:
        return redirect('store:home')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully! Welcome!')
            return redirect('store:home')
    else:
        form = CustomUserCreationForm()
    
    context = {'form': form}
    return render(request, 'store/register.html', context)


@require_POST
def chatbot_api(request):
    try:
        data = json.loads(request.body)
        message = data.get('message', '')
        
        api_key = os.environ.get('OPENAI_API_KEY')
        
        if not api_key:
            return JsonResponse({
                'response': "I'm here to help you find products and answer questions about our store. How can I assist you today?"
            })
        
        from openai import OpenAI
        
        client = OpenAI(api_key=api_key)
        
        products = Product.objects.filter(is_active=True)[:20]
        product_info = ", ".join([f"{p.name} (${p.price})" for p in products])
        categories = Category.objects.filter(is_active=True)
        category_info = ", ".join([c.name for c in categories])
        
        system_prompt = f"""You are a helpful shopping assistant for ShopMart, an online e-commerce store.
        
Available categories: {category_info}
Some products: {product_info}

Help customers:
- Find products they're looking for
- Answer questions about products, shipping, returns
- Provide recommendations based on their needs
- Guide them through the checkout process

Keep responses concise and helpful. If asked about specific products, suggest browsing our catalog.
Shipping is free on orders over $500. Returns are accepted within 30 days."""
        
        response = client.chat.completions.create(
            model="gpt-5",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ],
            max_completion_tokens=150
        )
        
        bot_response = response.choices[0].message.content
        
        return JsonResponse({'response': bot_response})
        
    except Exception as e:
        return JsonResponse({
            'response': "I'm here to help! You can ask me about products, shipping, returns, or anything else about our store."
        })


@require_POST
def apply_coupon(request):
    try:
        data = json.loads(request.body)
        code = data.get('code', '').strip().upper()
        
        cart = get_or_create_cart(request)
        
        try:
            coupon = Coupon.objects.get(
                code=code,
                is_active=True,
                valid_from__lte=timezone.now(),
                valid_until__gte=timezone.now()
            )
            
            if coupon.min_order_amount > cart.total:
                return JsonResponse({
                    'success': False,
                    'message': f'Minimum order amount is ${coupon.min_order_amount}'
                })
            
            if coupon.usage_limit and coupon.used_count >= coupon.usage_limit:
                return JsonResponse({
                    'success': False,
                    'message': 'This coupon has expired'
                })
            
            if coupon.discount_type == 'percentage':
                discount = cart.total * (coupon.discount_value / 100)
                if coupon.max_discount:
                    discount = min(discount, coupon.max_discount)
            else:
                discount = coupon.discount_value
            
            return JsonResponse({
                'success': True,
                'discount': float(discount),
                'message': f'Coupon applied! You saved ${discount:.2f}'
            })
            
        except Coupon.DoesNotExist:
            return JsonResponse({
                'success': False,
                'message': 'Invalid coupon code'
            })
            
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': 'Error applying coupon'
        })
