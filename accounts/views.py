from django.shortcuts import render,redirect
from .models import Product
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login

# Create your views here.
def index(request):
    products = Product.objects.all()
    return render(request, 'accounts/first.html',{'product':products})

def add_product(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        quantity = request.POST.get('quantity')
        price = request.POST.get('price')
        description = request.POST.get('description')
        image = request.FILES.get('image')
        obj = Product(name=name,quantity=quantity,price=price,description=description,image=image)
        obj.save()
        return redirect('hello')

def product_delete(request,pk):
    product = Product.objects.get(id=pk)
    product.delete()
    return redirect('hello')

def product_edit(request,pk):
    product = Product.objects.get(id=pk)
    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.description = request.POST.get('description')
        product.quantity = request.POST.get('quantity')
        product.price = request.POST.get('price')
        if request.FILES.get('image'):
            product.image =request.FILES.get('image')
        product.save()
        return redirect('hello')
    return render(request,'accounts/edit.html',{'product':product})

def user_signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        # Check passwords match
        if password1 != password2:
            messages.error(request, "Passwords do not match.")
            return redirect('login')
        # Check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect('login')
        # Check if email is used
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect('login')
        # Create user
        user = User.objects.create_user(username=username, email=email, password=password1,first_name=first_name,last_name=last_name)
        user.save()
        messages.success(request, "Account created successfully! Please log in.")
        return redirect('hello')
    return render(request, 'accounts/login.html')

def login_user(request):
    if request.method == 'POST':
        un = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=un, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!')
            return redirect('hello')  
        else:
            messages.error(request, 'Invalid username or password.')
            return redirect('login1')

    return render(request, 'accounts/login1.html')


        