from __future__ import annotations

from typing import Any, Dict, Optional

from django.core.exceptions import ValidationError


class SubjectService:
    """Application service placeholder for future subject management actions."""

    def __init__(self, request: Any = None) -> None:
        self.request = request

    def validate_subject_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        cleaned = {
            'name': (data.get('name') or '').strip(),
            'slug': (data.get('slug') or '').strip(),
            'description': (data.get('description') or '').strip(),
            'is_active': bool(data.get('is_active', True)),
        }
        if not cleaned['name']:
            raise ValidationError('Subject name is required.')
        return cleaned
