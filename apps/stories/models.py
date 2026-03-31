from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _
from taggit.managers import TaggableManager

class StoryCategory(models.Model):
    name  = models.CharField(max_length=100)
    slug  = models.SlugField(unique=True)
    class Meta: verbose_name_plural = _('Story Categories')
    def __str__(self):  return self.name
    def save(self, *a, **kw):
        if not self.slug: self.slug = slugify(self.name)
        super().save(*a, **kw)

class Story(models.Model):
    title           = models.CharField(max_length=300)
    slug            = models.SlugField(unique=True, max_length=320)
    category        = models.ForeignKey(StoryCategory, on_delete=models.SET_NULL,
                                        null=True, blank=True, related_name='stories')
    content_brahui  = models.TextField(_('Brahui Text'))
    content_urdu    = models.TextField(_('Urdu Translation'), blank=True)
    content_english = models.TextField(_('English Translation'), blank=True)
    author_source   = models.CharField(_('Author / Source'), max_length=200, blank=True)
    image           = models.ImageField(upload_to='stories/', blank=True, null=True)
    tags            = TaggableManager(blank=True)
    is_featured     = models.BooleanField(default=False)
    published_at    = models.DateField(auto_now_add=True)
    class Meta: ordering = ['-published_at']
    def __str__(self):  return self.title
    def save(self, *a, **kw):
        if not self.slug: self.slug = slugify(self.title)
        super().save(*a, **kw)
    def get_absolute_url(self):
        return reverse('stories:detail', kwargs={'slug': self.slug})

class Proverb(models.Model):
    brahui      = models.TextField(_('Brahui Proverb'))
    urdu        = models.TextField(_('Urdu Translation'))
    english     = models.TextField(_('English Translation'))
    meaning     = models.TextField(_('Meaning / Explanation'), blank=True)
    slug        = models.SlugField(unique=True, max_length=250)
    is_featured = models.BooleanField(default=False)
    created_at  = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ['brahui']
    def __str__(self):  return self.brahui[:60]
    def save(self, *a, **kw):
        if not self.slug: self.slug = slugify(self.brahui[:60])
        super().save(*a, **kw)
    def get_absolute_url(self):
        return reverse('stories:proverb_detail', kwargs={'slug': self.slug})
