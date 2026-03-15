from django import forms
from .models import Recipe, RecipeIngredient, RecipeImage
from django.forms.models import inlineformset_factory

class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ('name',)

RecipeIngredientFormSet = inlineformset_factory(
    Recipe,
    RecipeIngredient,
    fields=('quantity', 'ingredient',),
    extra=7,
    can_delete=False
)

class RecipeImageForm(forms.ModelForm):
    class Meta:
        model = RecipeImage
        fields = ('recipe_Image', 'description',)