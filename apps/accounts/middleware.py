from __future__ import annotations

from django.utils import timezone

from .services import AuthenticationService


class ActivityTrackingMiddleware:
    """Update last_activity on every authenticated request."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if getattr(request.user, 'is_authenticated', False):
            service = AuthenticationService(request)
            service.update_last_activity(request.user, request)
        return response
