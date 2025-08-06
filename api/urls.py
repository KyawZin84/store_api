from django.urls import path
from  .views.contact_views import *
from  .views.category_views import *
from .views.product_views import *

urlpatterns = [
     # Categories
     path('contacts/', contact_list, name='contact-list'),
     path('contact/create/', contact_create, name='contact_create'),
     path('contact/<int:pk>/delete/', contact_delete, name='contact-delete'),

     path('categories/',category_list, name='category-list'),
     path('categories/create/',category_create, name='category-create'),
     path('categories/<uuid:pk>/',category_detail, name='category-detail'),
     path('categories/<uuid:pk>/update/',category_update, name='category-update'),
     path('categories/<uuid:pk>/delete/',category_delete, name='category-delete'),

     path('products/',product_list, name='product-list'),
     path('products/create/',product_create, name='product-create'),
     path('products/<uuid:pk>/',product_detail, name='product-detail'),
     path('products/<uuid:pk>/update/',product_update, name='product-update'),
     path('products/<uuid:pk>/delete/',product_delete, name='product-delete'),
]