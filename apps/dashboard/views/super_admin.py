from django.contrib.auth import get_user_model
from django.shortcuts import redirect, render
from django.views.generic import TemplateView

from apps.accounts.models import Role
from ..services import DashboardService, RoleManagementService


class SuperAdminDashboardView(TemplateView):
    template_name = 'dashboard/super_admin/dashboard.html'

    def dispatch(self, request, *args, **kwargs):
        service = DashboardService()
        if not service.can_access_dashboard(request.user, 'super_admin'):
            return redirect('accounts_home')
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        service = DashboardService()
        context['page_title'] = 'Super Admin Dashboard'
        context['stats'] = service.get_dashboard_stats()
        context['recent_logins'] = service.get_recent_logins(limit=6)
        context['menu_items'] = service.get_menu_items('super_admin')
        context['roles'] = Role.objects.filter(is_active=True).order_by('name')
        context['role_service'] = RoleManagementService()
        context['users'] = get_user_model().objects.select_related('role').order_by('-last_login')[:10]
        return context
