from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class User(AbstractUser):
    ROLE_VIEWER      = 'viewer'
    ROLE_CONTRIBUTOR = 'contributor'
    ROLE_EDITOR      = 'editor'
    ROLE_CHOICES = [
        (ROLE_VIEWER,      _('Viewer')),
        (ROLE_CONTRIBUTOR, _('Contributor')),
        (ROLE_EDITOR,      _('Editor')),
    ]
    role    = models.CharField(_('role'), max_length=20, choices=ROLE_CHOICES, default=ROLE_VIEWER)
    avatar  = models.ImageField(_('avatar'), upload_to='avatars/', blank=True, null=True)
    bio     = models.TextField(_('bio'), blank=True)
    website = models.URLField(_('website'), blank=True)

    class Meta:
        verbose_name        = _('User')
        verbose_name_plural = _('Users')

    def is_contributor(self):
        return self.role in (self.ROLE_CONTRIBUTOR, self.ROLE_EDITOR) or self.is_staff
