from django.contrib import admin
from .models import CultureCategory, CultureArticle

@admin.register(CultureCategory)
class CultureCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'icon']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(CultureArticle)
class CultureArticleAdmin(admin.ModelAdmin):
    list_display  = ['title', 'category', 'is_featured', 'created_at']
    list_filter   = ['category', 'is_featured']
    search_fields = ['title']
    list_editable = ['is_featured']
    prepopulated_fields = {'slug': ('title',)}
