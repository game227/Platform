import os
import uuid

from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone as django_timezone
from django.utils.translation import gettext_lazy as _

from .managers import AccountProfileManager, CustomUserManager
from .validators import validate_display_name, validate_phone_number


class AuthenticationLog(models.Model):
    """Stores authentication-related events for auditing and security review."""

    EVENT_LOGIN_SUCCESS = 'login_success'
    EVENT_LOGIN_FAILED = 'login_failed'
    EVENT_LOGOUT = 'logout'
    EVENT_LOCKED_OUT = 'locked_out'

    EVENT_TYPES = [
        (EVENT_LOGIN_SUCCESS, _('Login Success')),
        (EVENT_LOGIN_FAILED, _('Login Failed')),
        (EVENT_LOGOUT, _('Logout')),
        (EVENT_LOCKED_OUT, _('Locked Out')),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='auth_logs',
        verbose_name=_('user'),
    )
    event_type = models.CharField(max_length=30, choices=EVENT_TYPES, verbose_name=_('event type'))
    ip_address = models.GenericIPAddressField(blank=True, null=True, verbose_name=_('ip address'))
    user_agent = models.TextField(blank=True, default='', verbose_name=_('user agent'))
    details = models.TextField(blank=True, default='', verbose_name=_('details'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('created at'))

    class Meta:
        verbose_name = _('authentication log')
        verbose_name_plural = _('authentication logs')
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.get_event_type_display()} - {self.user or "system"}'


class Role(models.Model):
    """Represents a high-level user role used across the academy platform."""

    SUPER_ADMIN = 'super_admin'
    ADMIN = 'admin'
    TEACHER = 'teacher'
    STUDENT = 'student'
    OBSERVER = 'observer'

    DEFAULT_ROLE_DEFINITIONS = [
        (SUPER_ADMIN, _('Super Administrator'), _('Full system access.')),
        (ADMIN, _('Administrator'), _('Platform management.')),
        (TEACHER, _('Teacher'), _('Course management.')),
        (STUDENT, _('Student'), _('Learning only.')),
        (OBSERVER, _('Observer'), _('Read-only access.')),
    ]

    name = models.CharField(max_length=50, unique=True, verbose_name=_('name'))
    slug = models.SlugField(max_length=50, unique=True, verbose_name=_('slug'))
    description = models.TextField(blank=True, default='', verbose_name=_('description'))
    is_active = models.BooleanField(default=True, verbose_name=_('active'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('created at'))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_('updated at'))

    class Meta:
        verbose_name = _('role')
        verbose_name_plural = _('roles')
        ordering = ['name']
        constraints = [
            models.UniqueConstraint(fields=['slug'], name='accounts_role_slug_unique'),
        ]
        indexes = [
            models.Index(fields=['slug'], name='accounts_role_slug_idx'),
            models.Index(fields=['is_active'], name='accounts_role_active_idx'),
        ]

    def __str__(self):
        return self.name

    def is_super_admin(self):
        return self.slug == self.SUPER_ADMIN

    def is_admin(self):
        return self.slug == self.ADMIN

    def is_teacher(self):
        return self.slug == self.TEACHER

    def is_student(self):
        return self.slug == self.STUDENT

    def is_observer(self):
        return self.slug == self.OBSERVER


class CustomUser(AbstractUser):
    """Production-ready custom user model for the academy platform."""

    GENDER_CHOICES = [
        ('male', _('Male')),
        ('female', _('Female')),
        ('other', _('Other')),
        ('prefer_not_to_say', _('Prefer not to say')),
    ]

    uuid = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
        db_index=True,
        verbose_name=_('uuid'),
    )
    email = models.EmailField(unique=True, db_index=True, verbose_name=_('email address'))
    phone = models.CharField(
        max_length=20,
        blank=True,
        default='',
        validators=[validate_phone_number],
        db_index=True,
        verbose_name=_('phone number'),
    )
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name=_('avatar'))
    birth_date = models.DateField(blank=True, null=True, verbose_name=_('birth date'))
    gender = models.CharField(
        max_length=20,
        blank=True,
        default='',
        choices=GENDER_CHOICES,
        verbose_name=_('gender'),
    )
    role = models.ForeignKey(
        'accounts.Role',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='users',
        db_index=True,
        verbose_name=_('role'),
    )
    language = models.CharField(max_length=10, default='en', verbose_name=_('language'))
    timezone = models.CharField(max_length=50, default='UTC', verbose_name=_('timezone'))
    bio = models.TextField(blank=True, default='', verbose_name=_('bio'))
    is_email_verified = models.BooleanField(default=False, verbose_name=_('email verified'))
    is_phone_verified = models.BooleanField(default=False, verbose_name=_('phone verified'))
    failed_login_count = models.PositiveIntegerField(default=0, verbose_name=_('failed login count'))
    locked_until = models.DateTimeField(blank=True, null=True, verbose_name=_('locked until'))
    last_login_ip = models.GenericIPAddressField(blank=True, null=True, verbose_name=_('last login ip'))
    last_activity = models.DateTimeField(default=django_timezone.now, verbose_name=_('last activity'))
    last_device = models.CharField(max_length=255, blank=True, default='', verbose_name=_('last device'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('created at'))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_('updated at'))

    objects = CustomUserManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']

    class Meta:
        app_label = 'accounts'
        verbose_name = _('user')
        verbose_name_plural = _('users')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['email'], name='accounts_customuser_email_idx'),
            models.Index(fields=['phone'], name='accounts_customuser_phone_idx'),
            models.Index(fields=['is_active', 'is_staff'], name='accounts_customuser_status_idx'),
        ]

    def clean(self):
        super().clean()
        if self.phone:
            validate_phone_number(self.phone)

    def save(self, *args, **kwargs):
        if self.email:
            self.email = self.email.lower().strip()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.get_full_name() or self.username

    def get_full_name(self):
        full_name = ' '.join(filter(None, [self.first_name, self.last_name])).strip()
        return full_name or self.username

    def get_short_name(self):
        return self.first_name or self.username

    def is_student(self):
        return bool(self.role and self.role.is_student())

    def is_teacher(self):
        return bool(self.role and self.role.is_teacher())

    def is_admin(self):
        return bool(self.role and self.role.is_admin())

    def is_super_admin(self):
        return bool(self.role and self.role.is_super_admin())

    def is_observer(self):
        return bool(self.role and self.role.is_observer())


def profile_avatar_upload_path(instance, filename):
    """Organize avatars under a per-user folder for easier management."""
    ext = os.path.splitext(filename)[1].lower()
    return f'profiles/avatars/{instance.user_id}/{uuid.uuid4().hex}{ext}'


class Profile(models.Model):
    """Detailed profile information for academy users."""

    GENDER_CHOICES = [
        ('male', _('Male')),
        ('female', _('Female')),
        ('other', _('Other')),
        ('prefer_not_to_say', _('Prefer not to say')),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile',
        verbose_name=_('user'),
    )
    avatar = models.ImageField(upload_to=profile_avatar_upload_path, blank=True, null=True, verbose_name=_('avatar'))
    first_name = models.CharField(max_length=150, blank=True, default='', verbose_name=_('first name'))
    last_name = models.CharField(max_length=150, blank=True, default='', verbose_name=_('last name'))
    phone = models.CharField(max_length=20, blank=True, default='', validators=[validate_phone_number], verbose_name=_('phone'))
    birth_date = models.DateField(blank=True, null=True, verbose_name=_('birth date'))
    gender = models.CharField(max_length=20, blank=True, default='', choices=GENDER_CHOICES, verbose_name=_('gender'))
    bio = models.TextField(blank=True, default='', verbose_name=_('bio'))
    region = models.CharField(max_length=150, blank=True, default='', verbose_name=_('region'))
    district = models.CharField(max_length=150, blank=True, default='', verbose_name=_('district'))
    school = models.CharField(max_length=200, blank=True, default='', verbose_name=_('school'))
    grade = models.CharField(max_length=100, blank=True, default='', verbose_name=_('grade'))
    study_language = models.CharField(max_length=50, blank=True, default='', verbose_name=_('study language'))
    target_university = models.CharField(max_length=200, blank=True, default='', verbose_name=_('target university'))
    target_faculty = models.CharField(max_length=200, blank=True, default='', verbose_name=_('target faculty'))
    preparation_direction = models.CharField(max_length=200, blank=True, default='', verbose_name=_('preparation direction'))
    joined_at = models.DateTimeField(default=django_timezone.now, verbose_name=_('joined at'))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_('updated at'))

    class Meta:
        verbose_name = _('profile')
        verbose_name_plural = _('profiles')
        ordering = ['-updated_at']

    def __str__(self):
        return self.display_name or self.user.get_username()

    @property
    def display_name(self):
        full_name = ' '.join(filter(None, [self.first_name, self.last_name])).strip()
        return full_name or self.user.get_username()


class AccountProfile(models.Model):
    """Base account profile model for future account management flows."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='account_profile',
        verbose_name=_('user'),
    )
    display_name = models.CharField(
        max_length=100,
        blank=True,
        default='',
        validators=[validate_display_name],
        verbose_name=_('display name'),
    )
    phone_number = models.CharField(
        max_length=20,
        blank=True,
        default='',
        validators=[validate_phone_number],
        verbose_name=_('phone number'),
    )
    bio = models.TextField(blank=True, default='', verbose_name=_('bio'))
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name=_('avatar'))
    timezone = models.CharField(max_length=50, default='UTC', verbose_name=_('timezone'))
    is_active = models.BooleanField(default=True, verbose_name=_('active'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('created at'))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_('updated at'))

    objects = AccountProfileManager()

    class Meta:
        verbose_name = _('account profile')
        verbose_name_plural = _('account profiles')
        ordering = ['-created_at']

    def __str__(self):
        return self.display_name or self.user.get_username()
