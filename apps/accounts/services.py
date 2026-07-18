import logging
import re
from datetime import timedelta
from typing import Any, Dict, List, Optional

from django.conf import settings
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.cache import cache
from django.core.exceptions import ValidationError
from django.core.files.images import get_image_dimensions
from django.db import IntegrityError, transaction
from django.db.models import Q
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from .models import AccountProfile, AuthenticationLog, Profile, Role

logger = logging.getLogger(__name__)
UserModel = get_user_model()


def get_account_profile(user: Any) -> Optional[AccountProfile]:
    """Return the related account profile for a user if one exists."""
    if user is None:
        return None
    return getattr(user, 'account_profile', None)


@transaction.atomic
def ensure_account_profile_for_user(user: Any, **overrides: Any) -> AccountProfile:
    """Ensure an account profile exists for a user and return it."""
    profile = get_account_profile(user)
    if profile is not None:
        return profile

    profile_data = {
        'user': user,
        'display_name': '',
        'phone_number': '',
        'bio': '',
        'timezone': 'UTC',
    }
    profile_data.update(overrides)
    return AccountProfile.objects.create(**profile_data)


def build_account_profile_data(user: Any, **overrides: Any) -> Dict[str, Any]:
    """Create the base payload for account profile creation or updates."""
    data = {
        'user': user,
        'display_name': '',
        'phone_number': '',
        'bio': '',
        'timezone': 'UTC',
    }
    data.update(overrides)
    return data


def prepare_account_summary(profile: Optional[AccountProfile]) -> Dict[str, Any]:
    """Prepare a small summary payload for the account UI layer."""
    if profile is None:
        return {}

    return {
        'display_name': profile.display_name or '',
        'is_active': profile.is_active,
        'timezone': profile.timezone or 'UTC',
    }


class AuthenticationService:
    """Service layer for authentication behavior."""

    def __init__(self, request: Any = None):
        self.request = request

    @property
    def max_failed_attempts(self) -> int:
        return int(getattr(settings, 'AUTH_MAX_FAILED_ATTEMPTS', 5))

    @property
    def lockout_duration(self) -> timedelta:
        seconds = int(getattr(settings, 'AUTH_LOCKOUT_DURATION_SECONDS', 900))
        return timedelta(seconds=seconds)

    def authenticate_user(self, username: str, password: str, request: Any = None) -> Optional[UserModel]:
        request = request or self.request
        if not username or not password:
            return None

        user = authenticate(request=request, username=username, password=password)
        if user is None:
            self._record_failed_attempt(username, request)
            self._log_event(None, 'login_failed', request, details=f'Failed login for {username}')
            logger.warning('Authentication failed for %s', username)
            return None

        self._reset_failed_attempts(user)
        self._update_last_login(user, request)
        self._log_event(user, 'login_success', request)
        logger.info('Authentication successful for %s', user.username)
        return user

    def login_user(self, user: UserModel, request: Any = None, remember_me: bool = False) -> bool:
        request = request or self.request
        if request is None:
            return False
        if not user.is_active:
            return False
        login(request, user)
        if remember_me:
            request.session.set_expiry(getattr(settings, 'SESSION_COOKIE_AGE', 60 * 60 * 24 * 7))
        else:
            request.session.set_expiry(getattr(settings, 'SESSION_TIMEOUT_SECONDS', 60 * 60 * 2))
        self._update_last_activity(user, request)
        return True

    def logout_user(self, user: Any = None, request: Any = None) -> None:
        request = request or self.request
        if request is None:
            return
        self._update_last_activity(user, request)
        self._log_event(user, 'logout', request)
        logout(request)
        logger.info('User logged out')

    def validate_credentials(self, username: str, password: str) -> bool:
        return bool(username and password)

    def reset_failed_attempts(self, user: UserModel) -> None:
        self._reset_failed_attempts(user)

    def update_last_login(self, user: UserModel, request: Any = None) -> None:
        self._update_last_login(user, request)

    def update_last_activity(self, user: UserModel, request: Any = None) -> None:
        self._update_last_activity(user, request)

    def is_account_locked(self, user: UserModel) -> bool:
        if user.locked_until and user.locked_until > timezone.now():
            return True
        return False

    def _record_failed_attempt(self, username: str, request: Any = None) -> None:
        user = None
        if '@' in username:
            user = UserModel.objects.filter(email__iexact=username).first()
        else:
            user = UserModel.objects.filter(username__iexact=username).first()

        if not user:
            return

        if self.is_account_locked(user):
            logger.warning('Account locked for %s', user.username)
            return

        user.failed_login_count += 1
        if user.failed_login_count >= self.max_failed_attempts:
            user.locked_until = timezone.now() + self.lockout_duration
            user.failed_login_count = self.max_failed_attempts
            logger.warning('Account locked due to repeated failed attempts for %s', user.username)
        user.save(update_fields=['failed_login_count', 'locked_until'])

    def _reset_failed_attempts(self, user: UserModel) -> None:
        if user.failed_login_count or user.locked_until:
            user.failed_login_count = 0
            user.locked_until = None
            user.save(update_fields=['failed_login_count', 'locked_until'])

    def _update_last_login(self, user: UserModel, request: Any = None) -> None:
        if request is None:
            return
        user.last_login = timezone.now()
        user.last_login_ip = self._get_client_ip(request)
        user.last_device = self._get_user_agent(request)
        user.save(update_fields=['last_login', 'last_login_ip', 'last_device'])

    def _update_last_activity(self, user: UserModel, request: Any = None) -> None:
        if user is None:
            return
        if request is None:
            user.last_activity = timezone.now()
            user.save(update_fields=['last_activity'])
            return
        user.last_activity = timezone.now()
        user.last_device = self._get_user_agent(request)
        user.save(update_fields=['last_activity', 'last_device'])

    def _get_client_ip(self, request: Any) -> Optional[str]:
        if request is None:
            return None
        return request.META.get('REMOTE_ADDR')

    def _get_user_agent(self, request: Any) -> str:
        if request is None:
            return ''
        return request.META.get('HTTP_USER_AGENT', '')

    def _log_event(self, user: Optional[UserModel], event_type: str, request: Any = None, details: str = '') -> None:
        AuthenticationLog.objects.create(
            user=user,
            event_type=event_type,
            ip_address=self._get_client_ip(request),
            user_agent=self._get_user_agent(request),
            details=details,
        )


class ProfileService:
    """Service layer for user profile management."""

    def __init__(self, request: Any = None):
        self.request = request

    def get_or_create_profile(self, user: Any) -> Profile:
        profile, _ = Profile.objects.select_related('user').get_or_create(user=user)
        return profile

    def can_edit_profile(self, actor: Any, target_user: Any) -> bool:
        if actor is None or target_user is None:
            return False
        if getattr(actor, 'is_superuser', False):
            return True
        if getattr(actor, 'is_super_admin', lambda: False)():
            return True
        if actor.pk == target_user.pk:
            return True
        if getattr(actor, 'is_admin', lambda: False)() and (
            getattr(target_user, 'is_student', lambda: False)() or getattr(target_user, 'is_teacher', lambda: False)()
        ):
            return True
        return False

    def validate_avatar(self, avatar: Any) -> None:
        if avatar is None:
            return
        if avatar.size > getattr(settings, 'PROFILE_AVATAR_MAX_SIZE', 2 * 1024 * 1024):
            raise ValidationError('Avatar size must be 2MB or less.')
        width, height = get_image_dimensions(avatar)
        if width and height and (width < 100 or height < 100):
            raise ValidationError('Avatar must be at least 100x100 pixels.')

    def update_profile(self, profile: Profile, data: Dict[str, Any], avatar: Any = None) -> Profile:
        self.validate_avatar(avatar)
        for field in [
            'first_name',
            'last_name',
            'phone',
            'birth_date',
            'gender',
            'bio',
            'region',
            'district',
            'school',
            'grade',
            'study_language',
            'target_university',
            'target_faculty',
            'preparation_direction',
        ]:
            value = data.get(field, None)
            if value is not None:
                setattr(profile, field, value)
        if avatar is not None:
            profile.avatar = avatar
        profile.save()
        return profile


class RegistrationService:
    """Service layer for public student registration."""

    def __init__(self, request: Any = None):
        self.request = request
        self.user_model = get_user_model()

    def register(self, data: Dict[str, Any]) -> Any:
        self._enforce_rate_limit()
        cleaned_data = self._prepare_registration_data(data)
        self._validate_registration(cleaned_data)
        role = self._get_student_role()
        try:
            user = self.user_model.objects.create_user(
                username=cleaned_data['username'],
                email=cleaned_data['email'],
                password=cleaned_data['password'],
                first_name=cleaned_data['first_name'],
                last_name=cleaned_data['last_name'],
                phone=cleaned_data['phone'],
                role=role,
                is_active=True,
            )
        except IntegrityError as exc:
            raise ValidationError({'__all__': ['A user with those details already exists.']}) from exc
        ensure_account_profile_for_user(user, display_name=self._build_display_name(user), phone_number=user.phone)
        return user

    def normalize_email(self, value: str) -> str:
        return (value or '').strip().lower()

    def normalize_username(self, value: str) -> str:
        return (value or '').strip().lower()

    def normalize_phone(self, value: str) -> str:
        return re.sub(r'\s+', '', (value or '').strip())

    def validate_password_strength(self, password: str) -> None:
        try:
            validate_password(password)
        except ValidationError as exc:
            raise ValidationError({'password': exc.messages}) from exc

    def username_exists(self, username: str) -> bool:
        return self.user_model.objects.filter(username__iexact=username).exists()

    def email_exists(self, email: str) -> bool:
        return self.user_model.objects.filter(email__iexact=email).exists()

    def phone_exists(self, phone: str) -> bool:
        if not phone:
            return False
        return self.user_model.objects.filter(phone__iexact=phone).exists()

    def _prepare_registration_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return {
            'first_name': self._clean_text(data.get('first_name')),
            'last_name': self._clean_text(data.get('last_name')),
            'username': self.normalize_username(data.get('username')),
            'email': self.normalize_email(data.get('email')),
            'phone': self.normalize_phone(data.get('phone')),
            'password': data.get('password') or '',
            'confirm_password': data.get('confirm_password') or '',
        }

    def _validate_registration(self, data: Dict[str, Any]) -> None:
        errors: Dict[str, List[str]] = {}

        if not data['first_name']:
            errors['first_name'] = ['First name is required.']
        if not data['last_name']:
            errors['last_name'] = ['Last name is required.']
        if not data['username']:
            errors['username'] = ['Username is required.']
        elif self.username_exists(data['username']):
            errors['username'] = ['A user with that username already exists.']
        if not data['email']:
            errors['email'] = ['Email is required.']
        elif self.email_exists(data['email']):
            errors['email'] = ['A user with that email already exists.']
        if data['phone'] and self.phone_exists(data['phone']):
            errors['phone'] = ['A user with that phone number already exists.']
        if data['password'] != data['confirm_password']:
            errors['confirm_password'] = ['Passwords do not match.']
        if not data['password']:
            errors['password'] = ['Password is required.']
        else:
            try:
                self.validate_password_strength(data['password'])
            except ValidationError as exc:
                errors['password'] = list(exc.messages)

        if errors:
            raise ValidationError(errors)

    def _enforce_rate_limit(self) -> None:
        if self.request is None:
            return
        key = f"registration_attempts:{self._get_client_identifier()}"
        attempts = cache.get(key, 0)
        if attempts >= 5:
            raise ValidationError({'__all__': ['Too many registration attempts. Please wait a few minutes and try again.']})
        cache.set(key, attempts + 1, 300)

    def _get_student_role(self) -> Role:
        role, created = Role.objects.get_or_create(
            slug=Role.STUDENT,
            defaults={'name': _('Student'), 'description': _('Public student account.'), 'is_active': True},
        )
        return role

    def _build_display_name(self, user: Any) -> str:
        names = [user.first_name, user.last_name]
        return ' '.join([name for name in names if name]).strip() or user.username

    def _clean_text(self, value: Any) -> str:
        if not value:
            return ''
        return str(value).strip()

    def _get_client_identifier(self) -> str:
        if self.request is None:
            return 'anonymous'
        return self.request.META.get('REMOTE_ADDR', 'unknown')


class RoleService:
    """Service layer for managing platform roles in a scalable way."""

    @staticmethod
    def get_default_definitions() -> List[Dict[str, str]]:
        return [
            {
                'slug': Role.SUPER_ADMIN,
                'name': _('Super Administrator'),
                'description': _('Full system access.'),
            },
            {
                'slug': Role.ADMIN,
                'name': _('Administrator'),
                'description': _('Platform management.'),
            },
            {
                'slug': Role.TEACHER,
                'name': _('Teacher'),
                'description': _('Course management.'),
            },
            {
                'slug': Role.STUDENT,
                'name': _('Student'),
                'description': _('Learning only.'),
            },
            {
                'slug': Role.OBSERVER,
                'name': _('Observer'),
                'description': _('Read-only access.'),
            },
        ]

    @classmethod
    @transaction.atomic
    def ensure_default_roles(cls) -> List[Role]:
        roles = []
        for definition in cls.get_default_definitions():
            role, created = Role.objects.get_or_create(
                slug=definition['slug'],
                defaults={
                    'name': definition['name'],
                    'description': definition['description'],
                    'is_active': True,
                },
            )
            if not created and role.name != definition['name']:
                role.name = definition['name']
                role.description = definition['description']
                role.save(update_fields=['name', 'description'])
            roles.append(role)
        return roles

    @staticmethod
    def get_active_roles() -> List[Role]:
        return list(Role.objects.filter(is_active=True).order_by('name'))

    @staticmethod
    def get_role_by_slug(slug: str) -> Optional[Role]:
        return Role.objects.filter(slug=slug).first()

    @staticmethod
    def validate_role(slug: str) -> Optional[Role]:
        if not slug:
            return None
        return Role.objects.filter(Q(slug=slug) | Q(name=slug)).first()
