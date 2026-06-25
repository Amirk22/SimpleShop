from django.urls import path
from . import views
from .models import Product
urlpatterns = [
    path('product-list-discount/', views.ProductListDiscount.as_view(),name = 'product-list-discount'),
    path('<slug:category_slug>/<slug:subcategory_slug>',views.ProductList.as_view(),name='product_list'),
    path('<slug:brand_slug>/',views.ProductListBrand.as_view(),name='product_list_brand'),
    path('<slug:category_slug>/<slug:subcategory_slug>/<int:pk>/', views.ProductDetail.as_view(),name = 'product_detail'),
]