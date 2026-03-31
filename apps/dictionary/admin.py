"""apps/dictionary/admin.py"""

from django.contrib import admin
from django.utils.html import format_html
from .models import DictionaryCategory, DictionaryWord


@admin.register(DictionaryCategory)
class DictionaryCategoryAdmin(admin.ModelAdmin):
    list_display  = ['name', 'name_brahui', 'slug', 'order']
    list_editable = ['order']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(DictionaryWord)
class DictionaryWordAdmin(admin.ModelAdmin):
    list_display   = ['word', 'meaning_english', 'part_of_speech', 'category',
                      'is_featured', 'is_word_of_day', 'view_count']
    list_filter    = ['part_of_speech', 'category', 'is_featured', 'is_word_of_day']
    search_fields  = ['word', 'meaning_english', 'meaning_urdu']
    list_editable  = ['is_featured', 'is_word_of_day']
    prepopulated_fields = {'slug': ('word',)}
    readonly_fields = ['view_count', 'created_at', 'updated_at']
    fieldsets = (
        ('Core', {
            'fields': ('word', 'slug', 'part_of_speech', 'category',
                       'transliteration', 'pronunciation')
        }),
        ('Meanings', {
            'fields': ('meaning_urdu', 'meaning_english')
        }),
        ('Examples', {
            'fields': ('example_brahui', 'example_urdu', 'example_english')
        }),
        ('Media', {
            'fields': ('audio_file',)
        }),
        ('Flags', {
            'fields': ('is_featured', 'is_word_of_day', 'wod_date')
        }),
        ('Meta', {
            'fields': ('view_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def audio_preview(self, obj):
        if obj.audio_file:
            return format_html('<audio controls src="{}"></audio>', obj.audio_file.url)
        return '—'
    audio_preview.short_description = 'Audio'
