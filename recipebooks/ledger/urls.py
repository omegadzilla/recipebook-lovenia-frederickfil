from django.urls import path
from .views import recipelist, recipe1, recipe2

urlpatterns = [
    path('recipe/1', recipe1, name="recipe-1"),
    path('recipe/2', recipe2, name="recipe-2"),
    path('recipes/list', recipelist, name="recipelist"),
]

app_name = "ledger"