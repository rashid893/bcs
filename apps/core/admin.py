from django.contrib import admin
from .models import SiteSettings, NewsletterSubscriber

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ['site_name', 'contact_email']

@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display  = ['email', 'is_active', 'created_at']
    list_filter   = ['is_active']
    search_fields = ['email']
