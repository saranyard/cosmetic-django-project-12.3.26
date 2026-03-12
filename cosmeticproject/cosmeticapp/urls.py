from django.urls import path
from . import views
from django.contrib import admin
from django.urls import path,include

from django.contrib.auth import views as auth_views #for login authentication

from django.conf import settings
from django.conf.urls.static import static


urlpatterns=[
    path('',views.home,name='home'),


    #  path('login/', views.CustomLoginView.as_view(), name='login'),
    # path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    # path('register/', views.register, name='register'),


    path('register/', views.register, name='register'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name='logout'),


    path('offer/',views.offer,name='offer'),
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
    path('cart/',views.cart_view,name='cart'),
    # path("cart/", views.cart_view, name="cart_view"),

    path("add-to-cart/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    
    path("products/<int:category_id>/", views.product_list, name="product_list"),

    path('product/<int:id>/', views.product_detail, name='product_detail'),

    path("cart/update/<int:item_id>/", views.update_cart, name="update_cart"),
    path("cart/remove/<int:item_id>/", views.remove_from_cart, name="remove_from_cart"),

    path('checkout/', views.checkout_view, name='checkout'),

    # path("order-success/<str:order_id>/", views.order_success, name="order_success"),
    # path('order-success/', views.order_success, name='order_success'),
    path("order-success/<int:order_id>/", views.order_success, name="order_success"),
    path('track-orders/', views.track_orders, name='track_orders'),


    path('search/', views.product_search, name='product_search'),

    # path('wishlist/add/<int:product_id>/', views.add_to_wishlist, name='add_to_wishlist'),

    # path('wishlist/', views.wishlist, name='wishlist'),





]





# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)