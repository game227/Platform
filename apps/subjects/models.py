from django.db import models
from django.utils.translation import gettext_lazy as _


class Subject(models.Model):
    """Placeholder subject model for future management features."""

    name = models.CharField(max_length=150, verbose_name=_('name'))
    slug = models.SlugField(max_length=150, unique=True, verbose_name=_('slug'))
    description = models.TextField(blank=True, default='', verbose_name=_('description'))
    is_active = models.BooleanField(default=True, verbose_name=_('active'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('created at'))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_('updated at'))

    class Meta:
        verbose_name = _('subject')
        verbose_name_plural = _('subjects')
        ordering = ['name']

    def __str__(self) -> str:
        return self.name
