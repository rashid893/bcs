from django.db import models
from django.utils.translation import gettext_lazy as _

class SiteSettings(models.Model):
    site_name        = models.CharField(max_length=100, default='Brahui Portal')
    tagline          = models.CharField(max_length=255, blank=True)
    logo             = models.ImageField(upload_to='site/', blank=True, null=True)
    favicon          = models.ImageField(upload_to='site/', blank=True, null=True)
    contact_email    = models.EmailField(blank=True)
    facebook         = models.URLField(blank=True)
    twitter          = models.URLField(blank=True)
    youtube          = models.URLField(blank=True)
    instagram        = models.URLField(blank=True)
    meta_description = models.TextField(blank=True)

    class Meta:
        verbose_name        = _('Site Settings')
        verbose_name_plural = _('Site Settings')

    def __str__(self):
        return self.site_name

class NewsletterSubscriber(models.Model):
    email      = models.EmailField(unique=True)
    is_active  = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = _('Newsletter Subscriber')
        verbose_name_plural = _('Newsletter Subscribers')

    def __str__(self):
        return self.email
