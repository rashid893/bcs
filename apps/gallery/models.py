from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _

class GalleryCategory(models.Model):
    name  = models.CharField(max_length=100)
    slug  = models.SlugField(unique=True)
    icon  = models.CharField(max_length=50, blank=True)
    class Meta: verbose_name_plural = _('Gallery Categories')
    def __str__(self):  return self.name
    def save(self, *a, **kw):
        if not self.slug: self.slug = slugify(self.name)
        super().save(*a, **kw)

class GalleryItem(models.Model):
    title       = models.CharField(max_length=200)
    slug        = models.SlugField(unique=True, max_length=250)
    category    = models.ForeignKey(GalleryCategory, on_delete=models.SET_NULL,
                                    null=True, blank=True, related_name='items')
    image       = models.ImageField(upload_to='gallery/')
    description = models.TextField(blank=True)
    is_featured = models.BooleanField(default=False)
    created_at  = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ['-created_at']
    def __str__(self):  return self.title
    def save(self, *a, **kw):
        if not self.slug: self.slug = slugify(self.title)
        super().save(*a, **kw)
