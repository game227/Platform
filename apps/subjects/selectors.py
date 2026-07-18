from __future__ import annotations

from typing import Iterable

from django.db.models import QuerySet

from .models import Subject


class SubjectSelector:
    """Selector layer for retrieving subject-related data."""

    def get_active_subjects(self) -> QuerySet[Subject]:
        return Subject.objects.filter(is_active=True).order_by('name')

    def get_subject_by_slug(self, slug: str) -> Subject | None:
        return Subject.objects.filter(slug=slug).first()

    def list_subjects(self) -> QuerySet[Subject]:
        return Subject.objects.select_related().order_by('name')
