from urllib import request
from django.shortcuts import render ,redirect
from django.http import HttpResponse
from .models import *
def veg_view(request):
    # CREATE
    if request.method == "POST":
        veg_model.objects.create(
            name=request.POST.get('name'),
            ingredients=request.POST.get('ingredients'),
            description=request.POST.get('description'),
            images=request.FILES.get('images')
        )
        return redirect('/')

    # LIST & SEARCH
    queryset = veg_model.objects.all()

    search = request.GET.get('search')
    print(search)

    if search:
        queryset = queryset.filter(name__icontains=search)
    context = {"veg_view": queryset}
    return render(request, "recipes/recipes.html", context)
def veg_update(request, id):
    queryset = veg_model.objects.get(id=id)

    if request.method == "POST":
        queryset.name = request.POST.get('name')
        queryset.ingredients = request.POST.get('ingredients')
        queryset.description = request.POST.get('description')

        # update image only if new image is uploaded
        if request.FILES.get('images'):
            queryset.images = request.FILES.get('images')
        
        queryset.save()
        return redirect('/')   # or redirect('veg') if using named url
    
    context = {'recipe': queryset}
    return render(request, "update_recipes.html", context)
    
def veg_delete(request, id):
    if request.method == "POST":
        veg_model.objects.get(id=id).delete()
    return redirect('/')
def veg_detail(request, id):
    recipe = veg_model.objects.get(id=id)
    context = {'recipe': recipe}
    return render(request, 'recipes/recipe_detail.html', context)