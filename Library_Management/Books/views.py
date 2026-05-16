from django.shortcuts import render,redirect,get_object_or_404
from .models import Books
# Create your views here.

def home(request):
    return render(request,'home.html')


def create(request):
    if request.method =='POST':
        name = request.POST.get('name')
        author = request.POST.get('author')
        date = request.POST.get('date')
        desc = request.POST.get('desc')
        price = request.POST.get('price') 
        Books.objects.create(name=name,author=author,date=date,desc=desc,price=price)   
        return redirect('display')    
    return render(request,'create.html')


def display(request):
    books = Books.objects.all()
    return render(request,'display.html',{'data':books})


def update(request,bid):
    data = get_object_or_404(Books,id=bid)
    if request.method=='POST':
        data.name = request.POST.get('name')
        data.author = request.POST.get('author')
        data.date = request.POST.get('date')
        data.desc = request.POST.get('desc')
        data.price = request.POST.get('price') 
        Books.save(data)
        return redirect('display')
    return render(request,'update.html',{'data':data})


def delete(request,bid):
    data = get_object_or_404(Books,id=bid)
    if request.method=='POST':
        Books.delete(data)
        return redirect('display')
    return render(request,'delete.html')