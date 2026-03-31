from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _

class CultureCategory(models.Model):
    name  = models.CharField(max_length=100)
    slug  = models.SlugField(unique=True)
    icon  = models.CharField(max_length=50, blank=True)
    class Meta:
        verbose_name_plural = _('Culture Categories')
        ordering = ['name']
    def __str__(self): return self.name
    def save(self, *a, **kw):
        if not self.slug: self.slug = slugify(self.name)
        super().save(*a, **kw)

class CultureArticle(models.Model):
    title       = models.CharField(max_length=300)
    slug        = models.SlugField(unique=True, max_length=320)
    category    = models.ForeignKey(CultureCategory, on_delete=models.SET_NULL,
                                    null=True, blank=True, related_name='articles')
    excerpt     = models.TextField(max_length=500)
    content     = models.TextField()
    image       = models.ImageField(upload_to='culture/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    created_at  = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ['-created_at']
    def __str__(self): return self.title
    def save(self, *a, **kw):
        if not self.slug: self.slug = slugify(self.title)
        super().save(*a, **kw)
    def get_absolute_url(self):
        return reverse('culture:detail', kwargs={'slug': self.slug})
