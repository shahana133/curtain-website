from django.shortcuts import render, get_object_or_404
from .models import Category, Product


def home(request):
    categories = Category.objects.all()
    products = Product.objects.all()
    return render(request, 'home.html', {
        'categories': categories,
        'products': products,
    })

def category_products(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category)
    return render(request, 'category_products.html', {
        'category': category,
        'products': products,
    })

# def product_detail(request, id):
#     product = get_object_or_404(Product, id=id)
#     return render(request, 'product_detail.html', {
#         'product': product
#     })

# def product_detail(request, id):
#     product = get_object_or_404(Product, id=id)
#     return render(request, 'product_detail.html', {
#         'product': product
#     })

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'showcase/product_detail.html', {
        'product': product
    })

def gallery(request):
    products = Product.objects.all()
    return render(request, 'gallery.html', {'products': products})    

def contact(request):
    return render(request, 'contact.html')    

# def category_products(request, id):
#     category = get_object_or_404(Category, id=id)
#     products = Product.objects.filter(category=category)

def roman(request):
    products = Product.objects.filter(category__name='Roman Blinds')
    return render(request, 'categories/roman.html', {'products': products})



def zebra(request):
    return render(request, 'zebra.html')

def triple(request):
    return render(request, 'triple.html')

def blackout(request):
    return render(request, 'blackout.html')

def venetian(request):
    return render(request, 'venetian.html')

def roller(request):
    return render(request, 'roller.html')

def pvc(request):
    return render(request, 'pvc.html')

def vertical(request):
    return render(request, 'vertical.html')

def designer(request):
    return render(request, 'designer.html')