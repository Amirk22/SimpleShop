from django.shortcuts import  redirect
from django.shortcuts import render, get_object_or_404
from .models import Cart, Product
from django.contrib.auth.decorators import login_required


# Create your views here.

def add_to_cart_form_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart_item, created = Cart.objects.get_or_create(user=request.user, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart')

@login_required
def cart_view(request):
    items = Cart.objects.filter(user=request.user)
    is_item = Cart.objects.filter(user=request.user).exists()
    total = sum([item.product.price * item.quantity for item in items])
    total_discount = sum([
        (item.product.final_price if item.product.has_discount else item.product.price) * item.quantity
        for item in items
    ])
    total_profit = sum([(item.product.price -item.product.final_price) * item.quantity for item in items if item.product.has_discount])
    has_discount_in_cart = any([item.product.has_discount for item in items])
    return render(request, 'cart/cart.html', {'items': items, 'total': total , 'total_discount': total_discount , 'has_discount_in_cart': has_discount_in_cart , 'total_profit': total_profit , 'is_item': is_item})

def add_cart_item_quantity(request, product_id):
    cart_item =Cart.objects.get(user=request.user, product=Product.objects.get(id=product_id))
    if request.method == "POST":
        cart_item.quantity += 1
        cart_item.save()
        return redirect('cart')

def remove_cart_item_quantity(request, product_id):
    cart_item =Cart.objects.get(user=request.user, product=Product.objects.get(id=product_id))
    if request.method == "POST":
        cart_item.quantity -= 1
        if cart_item.quantity <= 0:
            cart_item.delete()
        else:
            cart_item.save()
        return redirect('cart')

def delete_item_card(request, product_id):
    cart_item =Cart.objects.get(user=request.user, product=Product.objects.get(id=product_id))
    cart_item.delete()
    return redirect('cart')


