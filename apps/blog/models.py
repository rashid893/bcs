from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _
from django.conf import settings
from taggit.managers import TaggableManager

class BlogCategory(models.Model):
    name  = models.CharField(max_length=100)
    slug  = models.SlugField(unique=True)
    class Meta:
        verbose_name_plural = _('Blog Categories')
    def __str__(self):  return self.name
    def save(self, *a, **kw):
        if not self.slug: self.slug = slugify(self.name)
        super().save(*a, **kw)
    def get_absolute_url(self):
        return reverse('blog:category', kwargs={'slug': self.slug})

class BlogPost(models.Model):
    STATUS_DRAFT     = 'draft'
    STATUS_PUBLISHED = 'published'
    STATUS_CHOICES   = [(STATUS_DRAFT, _('Draft')), (STATUS_PUBLISHED, _('Published'))]

    title        = models.CharField(max_length=300)
    slug         = models.SlugField(unique=True, max_length=320)
    author       = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                     null=True, blank=True, related_name='posts')
    category     = models.ForeignKey(BlogCategory, on_delete=models.SET_NULL,
                                     null=True, blank=True, related_name='posts')
    summary      = models.TextField(max_length=500)
    content      = models.TextField()
    image        = models.ImageField(upload_to='blog/', blank=True, null=True)
    tags         = TaggableManager(blank=True)
    status       = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_DRAFT)
    is_featured  = models.BooleanField(default=False)
    meta_description = models.TextField(blank=True, max_length=160)
    published_at = models.DateTimeField(null=True, blank=True)
    created_at   = models.DateTimeField(auto_now_add=True)
    updated_at   = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-published_at', '-created_at']

    def __str__(self):  return self.title
    def save(self, *a, **kw):
        if not self.slug: self.slug = slugify(self.title)
        super().save(*a, **kw)
    def get_absolute_url(self):
        return reverse('blog:detail', kwargs={'slug': self.slug})
