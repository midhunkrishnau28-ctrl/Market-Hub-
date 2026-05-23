from .models import Cart, Category


def cart_count(request):
    count = 0
    if request.user.is_authenticated:
        try:
            cart = Cart.objects.get(user=request.user)
            count = cart.item_count
        except Cart.DoesNotExist:
            pass
    else:
        session_id = request.session.session_key
        if session_id:
            try:
                cart = Cart.objects.get(session_id=session_id)
                count = cart.item_count
            except Cart.DoesNotExist:
                pass
    return {'cart_count': count}


def categories(request):
    return {
        'nav_categories': Category.objects.filter(is_active=True, parent__isnull=True)[:8]
    }
