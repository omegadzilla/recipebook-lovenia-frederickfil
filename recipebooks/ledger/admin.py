from django.contrib import admin
from django.contrib import auth
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User

from .models import Profile, Recipe, Ingredient, RecipeIngredient, RecipeImage
# Register your models here.

class ProfileInLine(admin.StackedInline):
    model = Profile
    can_delete = False

class UserAdmin(auth.admin.UserAdmin):
    inlines = [ProfileInLine,]

class RecipeIngredientInLine(admin.TabularInline):
    model = RecipeIngredient
    can_delete = True

class RecipeImageInLine(admin.TabularInline):
    model = RecipeImage
    can_delete = True

class RecipeAdmin(admin.ModelAdmin):
    model = Recipe
    inlines = [RecipeIngredientInLine,RecipeImageInLine,]

class IngredientAdmin(admin.ModelAdmin):
    model = Ingredient

admin.site.unregister(User)
admin.site.register(User, UserAdmin)
admin.site.register(Recipe, RecipeAdmin)
admin.site.register(Ingredient, IngredientAdmin)

