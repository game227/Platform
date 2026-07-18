from django.urls import path

from .views import AccountsHomeView, LoginView, LogoutView, PermissionDeniedView, ProfileDetailView, ProfileUpdateView, RegistrationView, home

urlpatterns = [
    path('', home, name='accounts_home'),
    path('home/', AccountsHomeView.as_view(), name='accounts_home_view'),
    path('register/', RegistrationView.as_view(), name='accounts_register'),
    path('login/', LoginView.as_view(), name='accounts_login'),
    path('logout/', LogoutView.as_view(), name='accounts_logout'),
    path('profile/<str:username>/', ProfileDetailView.as_view(), name='accounts_profile'),
    path('profile/<str:username>/edit/', ProfileUpdateView.as_view(), name='accounts_profile_edit'),
    path('permission-denied/', PermissionDeniedView.as_view(), name='permission_denied'),
]
