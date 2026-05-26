from itertools import product

from django.shortcuts import render, redirect

from demoapp.forms import ProductForm
from demoapp.models import Product

# Create your views here.
def index(request):
    return render(request,'index.html')
def product_demo(request):
    forms=ProductForm()
    if request.method == 'POST':
        forms=ProductForm(request.POST)
        if forms.is_valid():
            forms.save()
            return redirect('function1')
    return render(request,'product_demo.html',{'forms':forms})
def product_read(request):
    data=Product.objects.all()
    return render(request,'product_read.html',{'data':data})
def product_edit(request ,id):
    data=Product.objects.get(id=id)
    if request.method == 'POST':
        forms=ProductForm(request.POST,instance=data)
        if forms.is_valid():
            forms.save()
            return redirect('function3')
    else:
        forms=ProductForm(instance=data)
        return render(request,'product_edit.html',{'forms':forms})
def product_delete(request,id):
    data=Product.objects.get(id=id)
    data.delete()
    return redirect('function3')
