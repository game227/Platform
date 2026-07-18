from django.urls import path

from .views.admin import AdminDashboardView
from .views.super_admin import SuperAdminDashboardView

urlpatterns = [
    path('', SuperAdminDashboardView.as_view(), name='dashboard_home'),
    path('super-admin/', SuperAdminDashboardView.as_view(), name='super_admin_dashboard'),
    path('admin/', AdminDashboardView.as_view(), name='admin_dashboard'),
]
