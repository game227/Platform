from django import forms
from django.core.exceptions import ValidationError

from .models import AccountProfile
from .services import AuthenticationService, RegistrationService


class RegistrationForm(forms.Form):
    """Public registration form for creating student accounts."""

    first_name = forms.CharField(max_length=150, required=True, label='First name')
    last_name = forms.CharField(max_length=150, required=True, label='Last name')
    username = forms.CharField(max_length=150, required=True, label='Username')
    email = forms.EmailField(required=True, label='Email')
    phone = forms.CharField(max_length=20, required=False, label='Phone')
    password = forms.CharField(widget=forms.PasswordInput, required=True, label='Password')
    confirm_password = forms.CharField(widget=forms.PasswordInput, required=True, label='Confirm password')

    def __init__(self, *args, **kwargs):
        self.service = kwargs.pop('service', RegistrationService())
        super().__init__(*args, **kwargs)

    def clean_username(self):
        username = self.cleaned_data.get('username', '').strip()
        if not username:
            return username
        normalized = self.service.normalize_username(username)
        if self.service.username_exists(normalized):
            raise forms.ValidationError('A user with that username already exists.')
        return normalized

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip()
        if not email:
            return email
        normalized = self.service.normalize_email(email)
        if self.service.email_exists(normalized):
            raise forms.ValidationError('A user with that email already exists.')
        return normalized

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '')
        if not phone:
            return ''
        normalized = self.service.normalize_phone(phone)
        if self.service.phone_exists(normalized):
            raise forms.ValidationError('A user with that phone number already exists.')
        return normalized

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError('Passwords do not match.')
        if password:
            try:
                self.service.validate_password_strength(password)
            except ValidationError as exc:
                raise forms.ValidationError(exc.messages) from exc
        return cleaned_data

    def save(self):
        return self.service.register(self.cleaned_data)


class LoginForm(forms.Form):
    """Authentication form that accepts username or email."""

    username = forms.CharField(max_length=150, required=True, label='Username or Email')
    password = forms.CharField(widget=forms.PasswordInput, required=True, label='Password')
    remember_me = forms.BooleanField(required=False, label='Remember me')

    def __init__(self, *args, **kwargs):
        self.service = kwargs.pop('service', AuthenticationService())
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()
        username = cleaned_data.get('username')
        password = cleaned_data.get('password')
        if not username:
            raise forms.ValidationError('Please enter your username or email.')
        if not password:
            raise forms.ValidationError('Please enter your password.')
        return cleaned_data


class AccountProfileForm(forms.ModelForm):
    """Form for managing account profile fields in a future UI flow."""

    class Meta:
        model = AccountProfile
        fields = ['display_name', 'phone_number', 'bio', 'avatar', 'timezone']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }
