from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.db import transaction
from .models import Recipe
from .forms import RecipeForm, RecipeIngredientFormSet, RecipeImageForm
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

@login_required
def recipeadd(request):
    form = RecipeForm()
    formset = RecipeIngredientFormSet()
    if request.method == 'POST':
        form = RecipeForm(request.POST)
        formset = RecipeIngredientFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
                recipe = form.save(commit=False)
                currentUser = request.user
                recipe.author = currentUser.profile
                recipe.save()

                formset.instance = recipe
                formset.save()

            return redirect('ledger:recipe_detail', id=recipe.pk)
    ctx = {
        'recipeform': form, 'formset': formset
    }
    return render(request, "ledger/recipeadd.html", ctx)

@login_required
def recipeaddimage(request, id):
    form = RecipeImageForm()
    if request.method == 'POST':
        form = RecipeImageForm(request.POST, request.FILES)
        if form.is_valid():
            recipeImage = form.save(commit=False)
            recipeOfImage = Recipe.objects.get(pk=id)
            recipeImage.recipe = recipeOfImage
            recipeImage.save()
            return redirect('ledger:recipe_detail', id=recipeImage.recipe.pk)
    ctx = {
        'recipeimageform': form
    }
    return render(request, "ledger/recipeimageadd.html", ctx)