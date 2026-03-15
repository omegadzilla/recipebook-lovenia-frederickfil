from django.urls import path
from .views import recipelist, recipe, recipeadd, recipeaddimage

urlpatterns = [
    path('recipe/<int:id>', recipe, name='recipe_detail'),
    path('recipes/list', recipelist, name='recipelist'),
    path('recipe/add', recipeadd, name='recipeadd'),
    path('recipe/<int:id>/add_image', recipeaddimage, name='recipeaddimage')
]

app_name = "ledger"