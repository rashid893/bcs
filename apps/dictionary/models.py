"""apps/dictionary/models.py"""

from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _
from django.utils import timezone


class DictionaryCategory(models.Model):
    name        = models.CharField(_('Name'), max_length=100)
    name_brahui = models.CharField(_('Brahui Name'), max_length=100, blank=True)
    slug        = models.SlugField(unique=True)
    icon        = models.CharField(max_length=50, blank=True, help_text='Font Awesome class e.g. fa-leaf')
    order       = models.PositiveSmallIntegerField(default=0)

    class Meta:
        verbose_name        = _('Dictionary Category')
        verbose_name_plural = _('Dictionary Categories')
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('dictionary:category', kwargs={'slug': self.slug})


class DictionaryWord(models.Model):
    PART_NOUN      = 'noun'
    PART_VERB      = 'verb'
    PART_ADJ       = 'adjective'
    PART_ADV       = 'adverb'
    PART_PRON      = 'pronoun'
    PART_PREP      = 'preposition'
    PART_CONJ      = 'conjunction'
    PART_INTERJ    = 'interjection'
    PART_PHRASE    = 'phrase'

    PART_CHOICES = [
        (PART_NOUN,   _('Noun')),
        (PART_VERB,   _('Verb')),
        (PART_ADJ,    _('Adjective')),
        (PART_ADV,    _('Adverb')),
        (PART_PRON,   _('Pronoun')),
        (PART_PREP,   _('Preposition')),
        (PART_CONJ,   _('Conjunction')),
        (PART_INTERJ, _('Interjection')),
        (PART_PHRASE, _('Phrase')),
    ]

    # Core fields
    word             = models.CharField(_('Brahui Word'), max_length=200, db_index=True)
    slug             = models.SlugField(unique=True, max_length=250)
    meaning_urdu     = models.TextField(_('Urdu Meaning'))
    meaning_english  = models.TextField(_('English Meaning'))
    transliteration  = models.CharField(_('Transliteration'), max_length=200, blank=True)
    pronunciation    = models.CharField(_('Pronunciation'), max_length=200, blank=True)
    part_of_speech   = models.CharField(_('Part of Speech'), max_length=20, choices=PART_CHOICES, blank=True)
    category         = models.ForeignKey(DictionaryCategory, on_delete=models.SET_NULL, null=True, blank=True,
                                         related_name='words')

    # Example sentences
    example_brahui   = models.TextField(_('Example (Brahui)'), blank=True)
    example_urdu     = models.TextField(_('Example (Urdu)'), blank=True)
    example_english  = models.TextField(_('Example (English)'), blank=True)

    # Audio
    audio_file       = models.FileField(_('Audio File'), upload_to='audio/words/', blank=True, null=True)

    # Flags
    is_featured      = models.BooleanField(_('Featured'), default=False)
    is_word_of_day   = models.BooleanField(_('Word of the Day'), default=False)
    wod_date         = models.DateField(_('WoD Date'), null=True, blank=True)
    view_count       = models.PositiveIntegerField(default=0)

    # Meta
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name        = _('Dictionary Word')
        verbose_name_plural = _('Dictionary Words')
        ordering = ['word']
        indexes  = [
            models.Index(fields=['word']),
            models.Index(fields=['meaning_english']),
        ]

    def __str__(self):
        return self.word

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.word)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('dictionary:word_detail', kwargs={'slug': self.slug})

    @classmethod
    def get_word_of_day(cls):
        today = timezone.localdate()
        return cls.objects.filter(wod_date=today).first() or \
               cls.objects.filter(is_word_of_day=True).order_by('?').first()
