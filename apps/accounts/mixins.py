from __future__ import annotations

from django.contrib.auth.mixins import AccessMixin
from django.core.exceptions import PermissionDenied
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect
from django.utils.translation import gettext_lazy as _

from .permissions import AuthorizationService


class BaseRoleRequiredMixin(AccessMixin):
    permission_denied_message = _('You do not have permission to access this page.')
    permission_denied_url_name = 'accounts:permission_denied'
    required_role = None

    def dispatch(self, request: HttpRequest, *args, **kwargs) -> HttpResponse:
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        auth = AuthorizationService.for_request(request)
        if getattr(request.user, 'is_superuser', False):
            return super().dispatch(request, *args, **kwargs)

        role_slug = getattr(getattr(request.user, 'role', None), 'slug', None)
        if self.required_role and role_slug != self.required_role:
            return self.handle_no_permission()

        return super().dispatch(request, *args, **kwargs)

    def handle_no_permission(self) -> HttpResponse:
        return redirect(self.permission_denied_url_name)


class SuperAdminRequiredMixin(BaseRoleRequiredMixin):
    required_role = 'super_admin'


class AdminRequiredMixin(BaseRoleRequiredMixin):
    required_role = 'admin'


class TeacherRequiredMixin(BaseRoleRequiredMixin):
    required_role = 'teacher'


class StudentRequiredMixin(BaseRoleRequiredMixin):
    required_role = 'student'


class ObserverRequiredMixin(BaseRoleRequiredMixin):
    required_role = 'observer'
