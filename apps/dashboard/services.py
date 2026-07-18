from __future__ import annotations

from typing import Any, Dict, List

from django.contrib.auth import get_user_model

from apps.accounts.models import Role


class DashboardService:
    """Service layer for dashboard metrics and role-aware navigation."""

    def __init__(self) -> None:
        self.user_model = get_user_model()

    def can_access_dashboard(self, user: Any, dashboard_type: str) -> bool:
        if user is None or not getattr(user, 'is_authenticated', False):
            return False
        if dashboard_type == 'super_admin':
            return user.is_super_admin()
        if dashboard_type == 'admin':
            return user.is_super_admin() or user.is_admin()
        return False

    def get_dashboard_stats(self) -> Dict[str, int]:
        users = self.user_model.objects.select_related('role')
        return {
            'total_users': users.count(),
            'active_students': users.filter(is_active=True, role__slug='student').count(),
            'teachers': users.filter(role__slug='teacher').count(),
            'courses': 0,
            'lessons': 0,
            'payments': 0,
        }

    def get_recent_logins(self, limit: int = 6) -> List[Any]:
        return list(
            self.user_model.objects.select_related('role').order_by('-last_login')[:limit]
        )

    def get_menu_items(self, dashboard_type: str) -> List[Dict[str, str]]:
        base_items = [
            {'label': 'Dashboard', 'slug': 'dashboard'},
            {'label': 'Users', 'slug': 'users'},
            {'label': 'Teachers', 'slug': 'teachers'},
            {'label': 'Students', 'slug': 'students'},
            {'label': 'Courses', 'slug': 'courses'},
            {'label': 'Lessons', 'slug': 'lessons'},
            {'label': 'Subjects', 'slug': 'subjects'},
            {'label': 'Exams', 'slug': 'exams'},
            {'label': 'Payments', 'slug': 'payments'},
            {'label': 'Reports', 'slug': 'reports'},
            {'label': 'Settings', 'slug': 'settings'},
            {'label': 'Profile', 'slug': 'profile'},
            {'label': 'Logout', 'slug': 'logout'},
        ]
        if dashboard_type == 'super_admin':
            return base_items
        return [item for item in base_items if item['slug'] not in {'settings'}]


class RoleManagementService:
    """Service layer for role-management rules."""

    def can_manage_roles(self, user: Any) -> bool:
        return bool(user and getattr(user, 'is_authenticated', False) and user.is_super_admin())

    def can_assign_role(self, actor: Any, target_role_slug: str) -> bool:
        if not self.can_manage_roles(actor):
            return False
        if target_role_slug in {'super_admin'}:
            return False
        return True

    def can_change_role(self, actor: Any, target_user: Any) -> bool:
        if not self.can_manage_roles(actor):
            return False
        if target_user and target_user.is_super_admin():
            return False
        return True
