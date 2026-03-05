from django.shortcuts import render
from django.http import HttpResponse
from .models import Recipe, Ingredient, RecipeIngredient
from django.contrib.auth.decorators import login_required

# Create your views here.
def recipelist(request):
    recipes = Recipe.objects.all()
    ctx = {
      'recipes': recipes
  }
    return render(request, "ledger/list.html", ctx)

@login_required
def recipe(request, id):
    ctx = {
        'recipe': Recipe.objects.get(pk=id)
    }
    return render(request, "ledger/recipe.html", ctx)