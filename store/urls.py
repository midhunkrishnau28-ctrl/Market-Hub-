from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'store'

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.product_list, name='product_list'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('category/<slug:slug>/', views.category_products, name='category_products'),
    path('search/', views.search, name='search'),
    
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/update/<int:item_id>/', views.update_cart_item, name='update_cart_item'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    
    path('wishlist/', views.wishlist, name='wishlist'),
    path('wishlist/add/<int:product_id>/', views.add_to_wishlist, name='add_to_wishlist'),
    path('wishlist/remove/<int:product_id>/', views.remove_from_wishlist, name='remove_from_wishlist'),
    
    path('checkout/', views.checkout, name='checkout'),
    path('checkout/address/', views.checkout_address, name='checkout_address'),
    path('checkout/payment/', views.checkout_payment, name='checkout_payment'),
    path('checkout/confirm/', views.checkout_confirm, name='checkout_confirm'),
    path('order/success/<str:order_number>/', views.order_success, name='order_success'),
    
    path('orders/', views.order_list, name='order_list'),
    path('order/<str:order_number>/', views.order_detail, name='order_detail'),
    path('order/<str:order_number>/track/', views.track_order, name='track_order'),
    path('order/<str:order_number>/cancel/', views.cancel_order, name='cancel_order'),
    
    path('return/<int:order_item_id>/', views.return_request, name='return_request'),
    
    path('review/<int:product_id>/', views.add_review, name='add_review'),
    
    path('account/', views.account_dashboard, name='account_dashboard'),
    path('account/profile/', views.profile, name='profile'),
    path('account/addresses/', views.address_list, name='address_list'),
    path('account/addresses/add/', views.add_address, name='add_address'),
    path('account/addresses/<int:address_id>/edit/', views.edit_address, name='edit_address'),
    path('account/addresses/<int:address_id>/delete/', views.delete_address, name='delete_address'),
    
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    path('api/chatbot/', views.chatbot_api, name='chatbot_api'),
    path('api/apply-coupon/', views.apply_coupon, name='apply_coupon'),
]
