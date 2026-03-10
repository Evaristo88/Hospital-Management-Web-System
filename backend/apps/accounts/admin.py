from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, UserMFASecret


@admin.register(User)
class HMSUserAdmin(UserAdmin):
    list_display = ("username", "email", "role", "is_active", "is_staff")
    list_filter = ("role", "is_active", "is_staff", "mfa_enabled")
    fieldsets = UserAdmin.fieldsets + (
        (
            "Security",
            {
                "fields": ("role", "mfa_enabled", "must_rotate_password"),
            },
        ),
    )


@admin.register(UserMFASecret)
class UserMFASecretAdmin(admin.ModelAdmin):
    list_display = ("user", "is_verified", "created_at", "updated_at")
    search_fields = ("user__username", "user__email")
