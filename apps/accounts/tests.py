from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from .models import AccountProfile, Role
from .services import AuthenticationService, ProfileService, RegistrationService, RoleService, ensure_account_profile_for_user, get_account_profile
from .validators import validate_display_name, validate_phone_number


class AccountProfileServiceTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username='tester', password='strong-pass123')

    def test_get_account_profile_returns_existing_profile_for_user(self):
        profile = get_account_profile(self.user)

        self.assertIsNotNone(profile)
        self.assertEqual(profile.user, self.user)

    def test_ensure_account_profile_for_user_creates_profile_when_missing(self):
        self.user.account_profile.delete()

        profile = ensure_account_profile_for_user(self.user)

        self.assertIsInstance(profile, AccountProfile)
        self.assertEqual(profile.user, self.user)
        self.assertTrue(profile.is_active)

    def test_ensure_account_profile_for_user_returns_existing_profile(self):
        existing_profile = get_account_profile(self.user)

        profile = ensure_account_profile_for_user(self.user)

        self.assertEqual(profile, existing_profile)


class CustomUserModelTests(TestCase):
    def test_create_user_sets_uuid_and_normalizes_email(self):
        user = get_user_model().objects.create_user(
            username='alice',
            email='ALICE@example.com',
            password='Strongpass123',
        )

        self.assertTrue(hasattr(user, 'uuid'))
        self.assertEqual(user.email, 'alice@example.com')
        self.assertEqual(user.get_full_name(), 'alice')

    def test_create_superuser_sets_staff_and_superuser_flags(self):
        user = get_user_model().objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='Strongpass123',
        )

        self.assertTrue(user.is_staff)
        self.assertTrue(user.is_superuser)


class RegistrationServiceTests(TestCase):
    def setUp(self):
        RoleService.ensure_default_roles()
        self.service = RegistrationService()

    def test_register_student_creates_active_user_with_student_role(self):
        user = self.service.register({
            'first_name': 'Ada',
            'last_name': 'Lovelace',
            'username': 'ada.student',
            'email': 'ADA@Example.com',
            'phone': ' +1 555 123 4567 ',
            'password': 'StrongPass123!',
            'confirm_password': 'StrongPass123!',
        })

        self.assertTrue(user.is_active)
        self.assertEqual(user.role.slug, Role.STUDENT)
        self.assertEqual(user.email, 'ada@example.com')
        self.assertEqual(user.username, 'ada.student')

    def test_register_rejects_duplicate_username(self):
        self.service.register({
            'first_name': 'Alice',
            'last_name': 'Example',
            'username': 'duplicate.user',
            'email': 'alice@example.com',
            'phone': '+15551234567',
            'password': 'StrongPass123!',
            'confirm_password': 'StrongPass123!',
        })

        with self.assertRaises(ValidationError):
            self.service.register({
                'first_name': 'Alice',
                'last_name': 'Example',
                'username': 'duplicate.user',
                'email': 'different@example.com',
                'phone': '+15551234568',
                'password': 'StrongPass123!',
                'confirm_password': 'StrongPass123!',
            })


class AuthenticationServiceTests(TestCase):
    def test_authenticate_user_returns_user_for_valid_credentials(self):
        user = get_user_model().objects.create_user(username='auth-user', email='auth@example.com', password='Strongpass123')

        authenticated = AuthenticationService().authenticate_user('auth-user', 'Strongpass123')

        self.assertEqual(authenticated, user)

    def test_locked_accounts_cannot_authenticate(self):
        user = get_user_model().objects.create_user(username='locked-user', email='locked@example.com', password='Strongpass123')
        user.failed_login_count = 5
        user.locked_until = timezone.now() + timedelta(minutes=10)
        user.save(update_fields=['failed_login_count', 'locked_until'])

        authenticated = AuthenticationService().authenticate_user('locked-user', 'Strongpass123')

        self.assertIsNone(authenticated)

    def test_inactive_accounts_cannot_login(self):
        user = get_user_model().objects.create_user(username='inactive-user', email='inactive@example.com', password='Strongpass123')
        user.is_active = False
        user.save(update_fields=['is_active'])

        authenticated = AuthenticationService().authenticate_user('inactive-user', 'Strongpass123')

        self.assertIsNone(authenticated)


class ProfileServiceTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username='profile-user', email='profile@example.com', password='Strongpass123')
        self.service = ProfileService()

    def test_profile_created_for_new_user(self):
        profile = self.service.get_or_create_profile(self.user)

        self.assertEqual(profile.user, self.user)
        self.assertTrue(profile.joined_at)

    def test_owner_can_edit_own_profile(self):
        self.assertTrue(self.service.can_edit_profile(self.user, self.user))

    def test_admin_can_edit_student_profile(self):
        admin = get_user_model().objects.create_user(username='admin-profile', email='admin-profile@example.com', password='Strongpass123')
        admin.role = Role.objects.create(slug=Role.ADMIN, name='Administrator', description='Admin role')
        admin.save(update_fields=['role'])
        self.user.role = Role.objects.create(slug=Role.STUDENT, name='Student', description='Student role')
        self.user.save(update_fields=['role'])

        self.assertTrue(self.service.can_edit_profile(admin, self.user))


class RoleServiceTests(TestCase):
    def test_default_roles_are_created(self):
        roles = RoleService.ensure_default_roles()

        self.assertEqual(len(roles), 5)
        self.assertTrue(Role.objects.filter(slug=Role.SUPER_ADMIN).exists())
        self.assertTrue(Role.objects.filter(slug=Role.OBSERVER).exists())

    def test_validate_role_returns_existing_role(self):
        role = RoleService.ensure_default_roles()[0]

        self.assertEqual(RoleService.validate_role(role.slug), role)

    def test_role_helper_methods(self):
        role = Role.objects.create(slug=Role.TEACHER, name='Teacher', description='Course management.')

        self.assertTrue(role.is_teacher())
        self.assertFalse(role.is_student())


class AccountProfileValidatorTests(TestCase):
    def test_phone_validator_rejects_invalid_phone_number(self):
        with self.assertRaises(ValidationError):
            validate_phone_number('abc')

    def test_display_name_validator_rejects_too_short_value(self):
        with self.assertRaises(ValidationError):
            validate_display_name('A')
