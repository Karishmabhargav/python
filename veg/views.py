from django.shortcuts import render ,redirect 
from django.contrib.auth.models import User 
from django.contrib import messages
from django.contrib.auth import authenticate, login 
from .models import * 
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
#@login_required(login_url='login')
def veg_view(request):
    if request.method == "POST":
        veg_model.objects.create(
            id=request.POST.get('id'),
            name=request.POST.get('name'),
            ingredients=request.POST.get('ingredients'),
            description=request.POST.get('description'),
            images=request.FILES.get('images')
        )
        return redirect('veg_view')
    queryset = veg_model.objects.all()
    search = request.GET.get('search')
    if search:
        queryset = queryset.filter(name__icontains=search)

    return render(request, "recipes/recipes.html", {"veg_view": queryset})
def veg_add(request):
    if request.method == "POST":
        veg_model.objects.create(
            name=request.POST.get('name'),
            ingredients=request.POST.get('ingredients'),
            description=request.POST.get('description'),
            images=request.FILES.get('images')
        )
        messages.success(request, "Recipe added successfully 🍽️")
        return redirect('veg_view')

    return render(request, "recipes/addrecipe.html")
def veg_update(request, id): 
    queryset = veg_model.objects.get(id=id) 
    if request.method == "POST":
        queryset.name = request.POST.get('name') 
        queryset.ingredients = request.POST.get('ingredients') 
        queryset.description = request.POST.get('description')  
        if request.FILES.get('images'): 
            queryset.images = request.FILES.get('images') 
        queryset.save() 
        return redirect('veg_view') 
    context = {'recipe': queryset} 
    return render(request, "recipes/update_recipes.html", context) 
def veg_delete(request, id): 
    if request.method == "POST": 
        veg_model.objects.get(id=id).delete() 
        return redirect('veg_view') 
def veg_detail(request, id): 
    recipe = veg_model.objects.get(id=id) 
    context = {'recipe': recipe} 
    return render(request, 'recipes/recipe_detail.html', context) 
def login_page(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Login successful 🎉")
            return redirect('veg_view')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'recipes/login.html')
def register_page(request): 
    if request.method == "POST": 
        username = request.POST.get('username', '').strip() 
        email = request.POST.get('email', '').strip() 
        password = request.POST.get('password', '').strip() 

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully 🎉")
        return redirect('') 

    return render(request, 'recipes/register.html')

def dashboard(request):
    # Summary counts
    total_recipes = veg_model.objects.count()
    total_users = User.objects.count()

    # Featured recipes (first 4)
    featured_recipes = veg_model.objects.all()[:4]

    # Recent recipes (latest 5)

    context = {
        'total_recipes': total_recipes,
        'total_users': total_users,
        'featured_recipes': featured_recipes,
    }

    return render(request, 'recipes/dashboard.html', context)
def logout_page(request):
    messages.success(request, "Logged out successfully")
    return redirect('login')
