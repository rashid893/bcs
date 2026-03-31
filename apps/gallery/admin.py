from django.contrib import admin
from .models import GalleryCategory, GalleryItem

@admin.register(GalleryCategory)
class GalleryCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'icon']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display  = ['title', 'category', 'is_featured', 'created_at']
    list_filter   = ['category', 'is_featured']
    list_editable = ['is_featured']
    prepopulated_fields = {'slug': ('title',)}
