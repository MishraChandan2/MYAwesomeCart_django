from itertools import product
from .models import Product
from django.http import HttpResponse
from django.shortcuts import render

from .models import Product
from math import ceil

# Create your views here.
def index(request):
    products = Product.objects.all()
    print(products)
    n=len(products)
    nSlides=n//4+ ceil((n/4)-n//4)
    params={'no_of_slides':nSlides,'range':range(1,nSlides),'products':products}
    return render(request,'shop/index.html',params)

def about(request):
    return render(request,'shop/about.html')

def contact(request):
    return HttpResponse("Contact")

def tracker(request):
    return HttpResponse("Tracker")

def search(request):
    return HttpResponse("Search")

def prodView(request):
    return HttpResponse("Productview")

def checkout(request):
    return HttpResponse("Checkout")