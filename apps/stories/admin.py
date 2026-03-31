from django.contrib import admin
from .models import StoryCategory, Story, Proverb

@admin.register(StoryCategory)
class StoryCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display  = ['title', 'category', 'author_source', 'is_featured', 'published_at']
    list_filter   = ['category', 'is_featured']
    search_fields = ['title']
    list_editable = ['is_featured']
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Proverb)
class ProverbAdmin(admin.ModelAdmin):
    list_display  = ['brahui', 'english', 'is_featured']
    list_filter   = ['is_featured']
    list_editable = ['is_featured']
    prepopulated_fields = {'slug': ('brahui',)}
