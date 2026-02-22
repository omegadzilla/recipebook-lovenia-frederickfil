from django.urls import path
from .views import recipelist, recipe

urlpatterns = [
    path('recipe/<int:id>', recipe, name="recipe"),
    path('recipes/list', recipelist, name="recipelist"),
]

app_name = "ledger"