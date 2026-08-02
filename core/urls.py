from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from store.views import (
    home_view, product_detail, add_to_cart,
    cart_detail, increase_cart, decrease_cart, remove_from_cart, checkout_view
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('product/<int:product_id>/', product_detail, name='product_detail'),
    path('add-to-cart/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('cart/', cart_detail, name='cart_detail'),
    path('cart/increase/<int:product_id>/', increase_cart, name='increase_cart'),
    path('cart/decrease/<int:product_id>/', decrease_cart, name='decrease_cart'),
    path('cart/remove/<int:product_id>/', remove_from_cart, name='remove_from_cart'),
    path('checkout/', checkout_view, name='checkout'),
]

# إضافة مسار الصور (Media) عشان تظهر في الموقع
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)