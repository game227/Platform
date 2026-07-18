from __future__ import annotations

from typing import Optional

from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model
from django.utils import timezone

UserModel = get_user_model()


class EmailOrUsernameBackend(ModelBackend):
    """Authenticate users by username or email while using the custom user model."""

    def authenticate(self, request, username=None, password=None, **kwargs):
        if username is None:
            username = kwargs.get(UserModel.USERNAME_FIELD)
        if not username or not password:
            return None

        user = None
        if '@' in username:
            kwargs = {'email__iexact': username}
        else:
            kwargs = {UserModel.USERNAME_FIELD + '__iexact': username}

        try:
            user = UserModel._default_manager.get(**kwargs)
        except UserModel.DoesNotExist:
            return None

        if getattr(user, 'locked_until', None) and user.locked_until > timezone.now():
            return None

        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
