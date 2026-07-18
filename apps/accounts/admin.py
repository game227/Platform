from django.contrib import admin

from .models import AccountProfile, AuthenticationLog, CustomUser, Profile, Role


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_at', 'updated_at')
    search_fields = ('name', 'slug', 'description')
    list_filter = ('is_active',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'phone', 'role', 'is_active', 'is_staff', 'is_superuser', 'created_at')
    search_fields = ('username', 'email', 'phone', 'first_name', 'last_name')
    list_filter = ('is_active', 'is_staff', 'is_superuser', 'gender', 'role')
    readonly_fields = ('uuid', 'created_at', 'updated_at', 'last_login')


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'display_name', 'phone', 'school', 'grade', 'updated_at')
    search_fields = ('user__username', 'first_name', 'last_name', 'phone', 'school')
    list_filter = ('gender', 'grade', 'updated_at')
    readonly_fields = ('joined_at', 'updated_at')


@admin.register(AccountProfile)
class AccountProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'display_name', 'phone_number', 'is_active', 'created_at')
    search_fields = ('user__username', 'display_name', 'phone_number')
    list_filter = ('is_active', 'created_at')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(AuthenticationLog)
class AuthenticationLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'event_type', 'ip_address', 'created_at')
    search_fields = ('user__username', 'user__email', 'details')
    list_filter = ('event_type', 'created_at')
    readonly_fields = ('created_at',)
