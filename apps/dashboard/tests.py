from django.contrib.auth import get_user_model
from django.test import TestCase

from .services import DashboardService, RoleManagementService


class DashboardAccessTests(TestCase):
    def setUp(self):
        self.UserModel = get_user_model()
        self.super_admin_role = self._create_role('super_admin', 'Super Admin')
        self.admin_role = self._create_role('admin', 'Admin')

    def _create_role(self, slug, name):
        from apps.accounts.models import Role

        return Role.objects.create(slug=slug, name=name, description='test role')

    def test_super_admin_can_access_super_admin_dashboard(self):
        user = self.UserModel.objects.create_user(username='superdash', email='superdash@example.com', password='Strongpass123')
        user.role = self.super_admin_role
        user.save(update_fields=['role'])

        service = DashboardService()
        self.assertTrue(service.can_access_dashboard(user, 'super_admin'))

    def test_admin_can_access_admin_dashboard(self):
        user = self.UserModel.objects.create_user(username='admindash', email='admindash@example.com', password='Strongpass123')
        user.role = self.admin_role
        user.save(update_fields=['role'])

        service = DashboardService()
        self.assertTrue(service.can_access_dashboard(user, 'admin'))

    def test_admin_cannot_manage_super_admin_roles(self):
        user = self.UserModel.objects.create_user(username='adminno', email='adminno@example.com', password='Strongpass123')
        user.role = self.admin_role
        user.save(update_fields=['role'])

        service = RoleManagementService()
        self.assertFalse(service.can_manage_roles(user))
