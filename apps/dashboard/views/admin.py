from django.shortcuts import redirect, render
from django.views.generic import TemplateView

from ..services import DashboardService


class AdminDashboardView(TemplateView):
    template_name = 'dashboard/admin/dashboard.html'

    def dispatch(self, request, *args, **kwargs):
        service = DashboardService()
        if not service.can_access_dashboard(request.user, 'admin'):
            return redirect('accounts_home')
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        service = DashboardService()
        context['page_title'] = 'Admin Dashboard'
        context['stats'] = service.get_dashboard_stats()
        context['recent_logins'] = service.get_recent_logins(limit=6)
        context['menu_items'] = service.get_menu_items('admin')
        return context
