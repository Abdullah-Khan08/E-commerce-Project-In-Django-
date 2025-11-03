from django.shortcuts import render,redirect


# Create your views here.

def home(request):
    return render(request,"index.html")

def shop(request):
    return render(request,"shop.html")

def about(request):
    return render(request,"about.html")

def blog(request):
    return render(request,"blog.html")

def blog_details(request):
    return render(request,"blog-details.html")

def contact(request):
    return render(request,"contact.html")
    
def  shop_details(request):
    return render(request,"shop-details.html")

def shoppingcart(request):
    return render(request,"shopping-cart.html")

def checkout(request):
    return render(request,"checkout.html")


