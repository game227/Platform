import re

from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

PHONE_PATTERN = re.compile(r'^\+?[0-9\s\-\(\)]+$')


def validate_phone_number(value):
    """Validate a phone number format in a lightweight, reusable way."""
    if value and not PHONE_PATTERN.fullmatch(value):
        raise ValidationError('Enter a valid phone number.')


def validate_display_name(value):
    """Ensure display names meet a minimal quality threshold."""
    if value and len(value.strip()) < 2:
        raise ValidationError('Display name must be at least 2 characters long.')


def validate_permission_target(value):
    """Validate permission target identifiers for future expansion."""
    if not value or not str(value).strip():
        raise ValidationError('Permission target is required.')


def normalize_email(value):
    """Normalize email addresses for consistent storage."""
    return (value or '').strip().lower()


def normalize_username(value):
    """Normalize usernames for consistent storage."""
    return (value or '').strip().lower()


def normalize_phone(value):
    """Normalize phone numbers by removing whitespace for consistent storage."""
    return re.sub(r'\s+', '', (value or '').strip())


def validate_password_strength(password, user=None):
    """Validate that a password satisfies Django's configured password rules."""
    try:
        validate_password(password, user=user)
    except ValidationError as exc:
        raise ValidationError(exc.messages) from exc
