from __future__ import annotations

from django.core.exceptions import ValidationError


def validate_subject_name(value: str) -> None:
    """Simple validator placeholder for future subject-name rules."""
    if not value or not value.strip():
        raise ValidationError('Subject name is required.')
