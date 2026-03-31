from django.contrib import admin
from .models import FoodCategory, FoodItem

@admin.register(FoodCategory)
class FoodCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display  = ['name_brahui', 'name_english', 'category', 'region', 'is_featured']
    list_filter   = ['category', 'is_featured']
    search_fields = ['name_brahui', 'name_english']
    list_editable = ['is_featured']
    prepopulated_fields = {'slug': ('name_brahui',)}
