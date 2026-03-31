from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _

class FoodCategory(models.Model):
    name  = models.CharField(max_length=100)
    slug  = models.SlugField(unique=True)
    image = models.ImageField(upload_to='foods/cats/', blank=True, null=True)

    class Meta:
        verbose_name_plural = _('Food Categories')
        ordering = ['name']

    def __str__(self):  return self.name
    def save(self, *a, **kw):
        if not self.slug: self.slug = slugify(self.name)
        super().save(*a, **kw)
    def get_absolute_url(self):
        return reverse('foods:category', kwargs={'slug': self.slug})

class FoodItem(models.Model):
    name_brahui  = models.CharField(_('Brahui Name'), max_length=200)
    name_urdu    = models.CharField(_('Urdu Name'),    max_length=200, blank=True)
    name_english = models.CharField(_('English Name'), max_length=200, blank=True)
    slug         = models.SlugField(unique=True, max_length=250)
    category     = models.ForeignKey(FoodCategory, on_delete=models.SET_NULL,
                                     null=True, blank=True, related_name='foods')
    description  = models.TextField()
    ingredients  = models.TextField()
    recipe       = models.TextField()
    region       = models.CharField(max_length=100, blank=True)
    significance = models.TextField(_('Cultural Significance'), blank=True)
    image        = models.ImageField(upload_to='foods/', blank=True, null=True)
    is_featured  = models.BooleanField(default=False)
    created_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name_brahui']

    def __str__(self):  return self.name_brahui
    def save(self, *a, **kw):
        if not self.slug:
            self.slug = slugify(self.name_brahui or self.name_english or 'food')
        super().save(*a, **kw)
    def get_absolute_url(self):
        return reverse('foods:detail', kwargs={'slug': self.slug})
