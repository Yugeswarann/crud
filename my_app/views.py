from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Recipe
# from django.views.decorators.csrf import csrf_exempt
# from django.http import JsonResponse
# import json

def recipes(request):
    if request.method == 'POST':
        data = request.POST
        recipe_image = request.FILES.get('recipe_image')
        recipe_name = data.get('recipe_name')
        recipe_description = data.get('recipe_description')

        Recipe.objects.create(
            recipe_image=recipe_image,
            recipe_name=recipe_name,
            recipe_description=recipe_description,
        )
        return redirect('view_recipes')
    return render(request, 'recipes.html',)


def view_recipes(request):
    query = request.GET.get('search')
    if query:
        recipes = Recipe.objects.filter(recipe_name__icontains=query)
    else:
        recipes = Recipe.objects.all()
    
    return render(request, 'view_recipes.html', {'recipes': recipes})


def delete_recipe(request, id):
    recipe = get_object_or_404(Recipe, id=id)

    if request.method == 'POST':
        recipe.delete()
        return redirect('view_recipes')  

    return render(request, 'delete_recipe.html', {'recipe': recipe})


def update_recipe(request, id):
    recipe = get_object_or_404(Recipe, id=id)
    if request.method == 'POST':
        data = request.POST
        recipe_name = data.get('recipe_name')
        recipe_description = data.get('recipe_description')
        recipe_image = request.FILES.get('recipe_image')

        recipe.recipe_name = recipe_name
        recipe.recipe_description = recipe_description
        if recipe_image:
            recipe.recipe_image = recipe_image
        recipe.save()
        return redirect('view_recipes')

    context = {'recipe': recipe}
    return render(request, 'update_recipe.html', context)










# @csrf_exempt  # only for testing — keep CSRF in production!
# def update_recipe(request, id):
#     recipe = get_object_or_404(Recipe, id=id)

#     if request.method == 'PUT':
#         # Parse PUT data from request body
#         try:
#             data = json.loads(request.body.decode('utf-8'))
#         except json.JSONDecodeError:
#             return JsonResponse({'error': 'Invalid JSON'}, status=400)

#         recipe_name = data.get('recipe_name')
#         recipe_description = data.get('recipe_description')

#         if recipe_name:
#             recipe.recipe_name = recipe_name
#         if recipe_description:
#             recipe.recipe_description = recipe_description

#         recipe.save()
#         return JsonResponse({'message': 'Recipe updated successfully'})

#     elif request.method == 'POST':
#         data = request.POST
#         recipe_name = data.get('recipe_name')
#         recipe_description = data.get('recipe_description')
#         recipe_image = request.FILES.get('recipe_image')

#         recipe.recipe_name = recipe_name
#         recipe.recipe_description = recipe_description
#         if recipe_image:
#             recipe.recipe_image = recipe_image
#         recipe.save()
#         return redirect('view_recipes')

#     context = {'recipe': recipe}
#     return render(request, 'update_recipe.html', context)