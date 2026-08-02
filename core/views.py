from django.shortcuts import render, get_object_or_404, redirect
from .models import Product

def home(request):
    products = Product.objects.all()
    return render(request, 'index.html', {'products': products})

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'product_detail.html', {'product': product})

# دالة البحث
def search_view(request):
    query = request.GET.get('q', '')
    products = Product.objects.filter(name__icontains=query) if query else Product.objects.all()
    return render(request, 'index.html', {'products': products})

# دالة سلة المشتريات (باستخدام الـ Session)
def cart_view(request):
    cart = request.session.get('cart', {})
    cart_products = []
    total_price = 0
    
    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=product_id)
        total_price += product.price * quantity
        cart_products.append({'product': product, 'quantity': quantity})
        
    return render(request, 'cart.html', {'cart_products': cart_products, 'total_price': total_price})

# دالة إضافة منتج للسلة
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    
    if str(product_id) in cart:
        cart[str(product_id)] += 1
    else:
        cart[str(product_id)] = 1
        
    request.session['cart'] = cart
    return redirect('cart')
def cart_detail(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total_price = 0
    
    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=product_id)
        total_item_price = product.price * quantity
        total_price += total_item_price
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'total_item_price': total_item_price
        })
        
    context = {
        'cart_items': cart_items,
        'total_price': total_price
    }
    return render(request, 'store/cart.html', context)