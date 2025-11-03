from django.urls import path
from . import views

urlpatterns =[
path("",views.home,name='home'),
path('about',views.about,name='about'),
path('blog',views.blog,name='blog'),
path('checkout',views.checkout,name='checkout'),
path('shop',views.shop,name='shop'),
path('contact',views.contact,name='contact'),
path('shop-details',views.shop_details,name='shop-details'),
path('shopping-cart',views.shoppingcart,name='shopping-cart'),
path('blog-details',views.blog_details,name="blog-details"),
]
