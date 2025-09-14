from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from menu.models import MenuItem
from .models import Order, OrderItem
import json


@login_required
def cart_view(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    
    for item_id, quantity in cart.items():
        try:
            menu_item = MenuItem.objects.get(id=item_id, is_available=True)
            item_total = menu_item.price * quantity
            cart_items.append({
                'menu_item': menu_item,
                'quantity': quantity,
                'total': item_total
            })
            total += item_total
        except MenuItem.DoesNotExist:
            # Remove invalid items from cart
            del request.session['cart'][item_id]
    
    request.session.modified = True
    
    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'orders/cart.html', context)


@require_POST
@login_required
def add_to_cart(request, item_id):
    menu_item = get_object_or_404(MenuItem, id=item_id, is_available=True)
    cart = request.session.get('cart', {})
    
    if str(item_id) in cart:
        cart[str(item_id)] += 1
    else:
        cart[str(item_id)] = 1
    
    request.session['cart'] = cart
    request.session.modified = True
    
    messages.success(request, f'{menu_item.name} added to cart!')
    return redirect('menu:menu_list')


@require_POST
@login_required
def remove_from_cart(request, item_id):
    cart = request.session.get('cart', {})
    
    if str(item_id) in cart:
        del cart[str(item_id)]
        request.session['cart'] = cart
        request.session.modified = True
        messages.success(request, 'Item removed from cart!')
    
    return redirect('orders:cart')


@require_POST
@login_required
def update_cart_quantity(request, item_id):
    try:
        quantity = int(request.POST.get('quantity', 1))
        if quantity <= 0:
            return remove_from_cart(request, item_id)
        
        cart = request.session.get('cart', {})
        cart[str(item_id)] = quantity
        request.session['cart'] = cart
        request.session.modified = True
        
        messages.success(request, 'Cart updated!')
    except ValueError:
        messages.error(request, 'Invalid quantity!')
    
    return redirect('orders:cart')


@login_required
def place_order(request):
    cart = request.session.get('cart', {})
    
    if not cart:
        messages.error(request, 'Your cart is empty!')
        return redirect('orders:cart')
    
    # Create order
    order = Order.objects.create(user=request.user)
    total = 0
    
    for item_id, quantity in cart.items():
        try:
            menu_item = MenuItem.objects.get(id=item_id, is_available=True)
            order_item = OrderItem.objects.create(
                order=order,
                menu_item=menu_item,
                quantity=quantity
            )
            total += order_item.price_at_time * quantity
        except MenuItem.DoesNotExist:
            messages.error(request, f'Item {item_id} is no longer available!')
            order.delete()
            return redirect('orders:cart')
    
    order.total_amount = total
    order.save()
    
    # Clear cart
    request.session['cart'] = {}
    request.session.modified = True
    
    messages.success(request, f'Order #{order.id} placed successfully! Total: ${total:.2f}')
    return redirect('orders:order_history')


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user)
    context = {
        'orders': orders,
    }
    return render(request, 'orders/order_history.html', context)


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    context = {
        'order': order,
    }
    return render(request, 'orders/order_detail.html', context)
