from django.urls import path

from .views import (
    category_view,
    delete_category_view,
    delete_product_view,
    delete_stock_view,
    filter_products_by_category,
    product_view,
    search_products_by_name,
    stock_view,
    update_category_view,
    update_product_view,
    update_stock_view,
)

urlpatterns = [
    path('products/', product_view, name='products'),
    path('products/<uuid:pk>/update/', update_product_view, name='update-product'),
    path('products/<uuid:pk>/delete/', delete_product_view, name='delete-product'),
    path('categories/', category_view, name='category'),
    path('categories/<uuid:pk>/update/', update_category_view, name='update-category'),
    path('categories/<uuid:pk>/delete/', delete_category_view, name='delete-category'),
    path('stocks/', stock_view, name='stocks'),
    path('stocks/<uuid:pk>/update/', update_stock_view, name='update-stock'),
    path('stocks/<uuid:pk>/delete/', delete_stock_view, name='delete-stock'),
    path('products/filter-by-category/<uuid:category_id>/', filter_products_by_category, name='filter-products-by-category'),
    path('products/search/', search_products_by_name, name='search-products-by-name'),
]