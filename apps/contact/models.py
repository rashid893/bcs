from django.db import models
from django.utils.translation import gettext_lazy as _

class ContactInquiry(models.Model):
    name       = models.CharField(max_length=150)
    email      = models.EmailField()
    subject    = models.CharField(max_length=200)
    message    = models.TextField()
    is_read    = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = _('Contact Inquiry')
        verbose_name_plural = _('Contact Inquiries')
        ordering = ['-created_at']

    def __str__(self): return f'{self.name} — {self.subject}'

class FAQ(models.Model):
    question  = models.CharField(max_length=300)
    answer    = models.TextField()
    order     = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering     = ['order']
        verbose_name = _('FAQ')

    def __str__(self): return self.question
