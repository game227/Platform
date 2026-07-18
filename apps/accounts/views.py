from django.contrib import messages
from django.contrib.auth import get_user_model, logout as django_logout
from django.core.exceptions import ValidationError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse, reverse_lazy
from django.views.generic import FormView, TemplateView

from .forms import LoginForm, RegistrationForm
from .profile_forms import ProfileForm, ProfileUpdateForm
from .services import AuthenticationService, ProfileService
from .models import Profile


class AccountsHomeView(TemplateView):
    """Placeholder landing view for the accounts app."""
    template_name = 'accounts/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Accounts'
        return context


class PermissionDeniedView(TemplateView):
    """User-friendly response for authorization failures."""
    template_name = 'accounts/permission_denied.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Access denied'
        return context


class RegistrationView(FormView):
    """Thin view for public student registration."""

    template_name = 'accounts/register.html'
    form_class = RegistrationForm
    success_url = reverse_lazy('accounts_register')

    def form_valid(self, form):
        try:
            form.save()
        except ValidationError as exc:
            form.add_error(None, exc)
            return self.form_invalid(form)

        messages.success(self.request, 'Registration successful. Your student account is ready.')
        return super().form_valid(form)


class LoginView(FormView):
    """Thin view for username/email-based authentication."""

    template_name = 'accounts/login.html'
    form_class = LoginForm

    def get_success_url(self):
        user = self.request.user
        if user.is_super_admin():
            return reverse('super_admin_dashboard')
        if user.is_admin():
            return reverse('admin_dashboard')
        if user.is_teacher():
            return reverse('teacher_dashboard')
        if user.is_student():
            return reverse('student_dashboard')
        if user.is_observer():
            return reverse('observer_dashboard')
        return reverse('accounts_home')

    def form_valid(self, form):
        service = AuthenticationService(self.request)
        user = service.authenticate_user(form.cleaned_data['username'], form.cleaned_data['password'], self.request)
        if user is None:
            messages.error(self.request, 'Invalid username/email or password.')
            return self.form_invalid(form)

        if not user.is_active:
            messages.error(self.request, 'This account is inactive.')
            return self.form_invalid(form)

        if service.is_account_locked(user):
            messages.error(self.request, 'This account is temporarily locked. Please try again later.')
            return self.form_invalid(form)

        if not service.login_user(user, self.request, remember_me=form.cleaned_data.get('remember_me', False)):
            messages.error(self.request, 'Unable to start a session for this account.')
            return self.form_invalid(form)

        messages.success(self.request, 'You are now logged in.')
        return super().form_valid(form)


class LogoutView(TemplateView):
    """Thin view for ending the current session."""

    template_name = 'accounts/logout.html'

    def get(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            service = AuthenticationService(request)
            service.logout_user(request.user, request)
            django_logout(request)
        return redirect('home')


class ProfileDetailView(TemplateView):
    """View to display a user's profile."""

    template_name = 'accounts/profile.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        profile_service = ProfileService(self.request)
        target_user = get_object_or_404(get_user_model(), username=kwargs.get('username'))
        profile = profile_service.get_or_create_profile(target_user)
        context['profile'] = profile
        context['can_edit'] = profile_service.can_edit_profile(self.request.user, target_user)
        return context


class ProfileUpdateView(FormView):
    """View to edit the current user's profile."""

    template_name = 'accounts/profile_edit.html'
    form_class = ProfileUpdateForm

    def dispatch(self, request, *args, **kwargs):
        self.profile_service = ProfileService(request)
        self.target_user = get_object_or_404(get_user_model(), username=kwargs.get('username'))
        if not self.profile_service.can_edit_profile(request.user, self.target_user):
            messages.error(request, 'You do not have permission to edit this profile.')
            return redirect('accounts_home')
        return super().dispatch(request, *args, **kwargs)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        profile = self.profile_service.get_or_create_profile(self.target_user)
        kwargs['instance'] = profile
        return kwargs

    def form_valid(self, form):
        profile = self.profile_service.get_or_create_profile(self.target_user)
        try:
            self.profile_service.update_profile(profile, form.cleaned_data, form.cleaned_data.get('avatar'))
        except ValidationError as exc:
            form.add_error(None, exc)
            return self.form_invalid(form)

        messages.success(self.request, 'Profile updated successfully.')
        return redirect('accounts_profile', username=self.target_user.username)


def home(request):
    return HttpResponse("Accounts app")
