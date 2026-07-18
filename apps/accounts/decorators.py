import functools
import logging
from typing import Callable, Optional

from django.contrib.auth.decorators import user_passes_test
from django.core.exceptions import PermissionDenied
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect
from django.urls import reverse_lazy

from .permissions import AuthorizationService

logger = logging.getLogger(__name__)


def _permission_denied_response(request: HttpRequest, message: str) -> HttpResponse:
    logger.warning('Permission denied for user %s: %s', getattr(request.user, 'username', 'anonymous'), message)
    return redirect('accounts:permission_denied')


def _role_required(role_name: str, message: Optional[str] = None):
    def decorator(view_func: Callable) -> Callable:
        @functools.wraps(view_func)
        def _wrapped_view(request: HttpRequest, *args, **kwargs):
            auth = AuthorizationService.for_request(request)
            if not getattr(request.user, 'is_authenticated', False):
                logger.warning('Unauthenticated access denied for %s', request.path)
                return redirect('accounts:permission_denied')
            if getattr(request.user, 'is_superuser', False):
                return view_func(request, *args, **kwargs)
            role_slug = getattr(getattr(request.user, 'role', None), 'slug', None)
            if role_slug != role_name:
                logger.warning('Permission denied for user %s on %s: required role %s', request.user.username, request.path, role_name)
                return _permission_denied_response(request, message or f'Role {role_name} required.')
            return view_func(request, *args, **kwargs)

        return _wrapped_view

    return decorator


def super_admin_required(view_func: Callable) -> Callable:
    return _role_required('super_admin')(view_func)


def admin_required(view_func: Callable) -> Callable:
    return _role_required('admin')(view_func)


def teacher_required(view_func: Callable) -> Callable:
    return _role_required('teacher')(view_func)


def student_required(view_func: Callable) -> Callable:
    return _role_required('student')(view_func)


def observer_required(view_func: Callable) -> Callable:
    return _role_required('observer')(view_func)
