from django.urls import path
from . import views

urlpatterns = [
    # Monolithic website home landing page
    path('', views.home_view, name='home'),
    
    # Product showcase detail pages
    path('product/<slug:slug>/', views.product_detail_view, name='product_detail'),
    
    # Consulting service details pages
    path('service/<slug:slug>/', views.service_detail_view, name='service_detail'),
    
    # Corporate Blog feed and article readings
    path('blogs/', views.blog_list_view, name='blog_list'),
    path('blog/<slug:slug>/', views.blog_detail_view, name='blog_detail'),
]
