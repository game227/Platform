from __future__ import annotations

from typing import Optional

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import validate_password

UserModel = get_user_model()


def get_login_identifier(username: str) -> str:
    return username.strip().lower()


def validate_password_policy(password: str, user: Optional[UserModel] = None) -> None:
    validate_password(password, user=user)


def get_session_timeout_seconds(remember_me: bool) -> int:
    if remember_me:
        return int(getattr(settings, 'SESSION_COOKIE_AGE', 60 * 60 * 24 * 7))
    return int(getattr(settings, 'SESSION_TIMEOUT_SECONDS', 60 * 60 * 2))
