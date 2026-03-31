from django.contrib import admin
from .models import BlogCategory, BlogPost

@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display  = ['title', 'author', 'category', 'status', 'is_featured', 'published_at']
    list_filter   = ['status', 'category', 'is_featured']
    search_fields = ['title', 'summary']
    list_editable = ['status', 'is_featured']
    prepopulated_fields = {'slug': ('title',)}
