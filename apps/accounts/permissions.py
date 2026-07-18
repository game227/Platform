from __future__ import annotations

from typing import Any, Optional

from django.core.exceptions import PermissionDenied
from django.http import HttpRequest
from django.utils.translation import gettext_lazy as _


class AuthorizationService:
    """Central service for evaluating role-based permissions."""

    def __init__(self, user: Optional[Any] = None):
        self.user = user

    @property
    def is_authenticated(self) -> bool:
        return bool(self.user and self.user.is_authenticated)

    def _get_role_slug(self) -> Optional[str]:
        if not self.is_authenticated:
            return None
        role = getattr(self.user, 'role', None)
        return getattr(role, 'slug', None)

    def can_manage_users(self) -> bool:
        return self.is_super_admin() or self.is_admin()

    def can_manage_admins(self) -> bool:
        return self.is_super_admin()

    def can_manage_teachers(self) -> bool:
        return self.is_super_admin() or self.is_admin()

    def can_manage_students(self) -> bool:
        return self.is_super_admin() or self.is_admin()

    def can_manage_courses(self) -> bool:
        return self.is_super_admin() or self.is_admin() or self.is_teacher()

    def can_manage_lessons(self) -> bool:
        return self.is_super_admin() or self.is_admin() or self.is_teacher()

    def can_manage_exams(self) -> bool:
        return self.is_super_admin() or self.is_admin() or self.is_teacher()

    def can_manage_payments(self) -> bool:
        return self.is_super_admin() or self.is_admin()

    def can_view_reports(self) -> bool:
        return self.is_super_admin() or self.is_admin() or self.is_teacher()

    def can_change_roles(self) -> bool:
        return self.is_super_admin()

    def can_view_purchased_courses(self) -> bool:
        return self.is_student()

    def can_watch_lessons(self) -> bool:
        return self.is_student() or self.is_teacher() or self.is_admin() or self.is_super_admin()

    def can_take_exams(self) -> bool:
        return self.is_student() or self.is_teacher() or self.is_admin() or self.is_super_admin()

    def can_view_profile(self) -> bool:
        return self.is_authenticated

    def can_manage_own_courses(self) -> bool:
        return self.is_teacher() or self.is_super_admin() or self.is_admin()

    def can_manage_own_lessons(self) -> bool:
        return self.is_teacher() or self.is_super_admin() or self.is_admin()

    def can_view_own_students(self) -> bool:
        return self.is_teacher() or self.is_super_admin() or self.is_admin()

    def is_super_admin(self) -> bool:
        return self._get_role_slug() == 'super_admin'

    def is_admin(self) -> bool:
        return self._get_role_slug() == 'admin'

    def is_teacher(self) -> bool:
        return self._get_role_slug() == 'teacher'

    def is_student(self) -> bool:
        return self._get_role_slug() == 'student'

    def is_observer(self) -> bool:
        return self._get_role_slug() == 'observer'

    def assert_permission(self, permission: bool, message: Optional[str] = None) -> None:
        if not permission:
            raise PermissionDenied(message or _('You do not have permission to perform this action.'))

    @classmethod
    def for_request(cls, request: HttpRequest) -> 'AuthorizationService':
        return cls(getattr(request, 'user', None))

    @classmethod
    def for_user(cls, user: Any) -> 'AuthorizationService':
        return cls(user)


class PermissionError(PermissionDenied):
    """Raised when a user violates an authorization rule."""

    def __init__(self, message: str = _('Access denied.')):
        super().__init__(message)
