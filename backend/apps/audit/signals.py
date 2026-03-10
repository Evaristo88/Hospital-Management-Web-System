from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver

from .models import AuditLog


@receiver(user_logged_in)
def on_user_logged_in(sender, request, user, **kwargs):
    AuditLog.objects.create(
        actor=user,
        action="AUTH_LOGIN_SUCCESS",
        resource_type="user",
        resource_id=str(user.id),
        metadata_json={
            "username": user.username,
            "path": getattr(request, "path", ""),
        },
        ip_address=(request.META.get("REMOTE_ADDR") if request else None),
    )


@receiver(user_logged_out)
def on_user_logged_out(sender, request, user, **kwargs):
    AuditLog.objects.create(
        actor=user,
        action="AUTH_LOGOUT",
        resource_type="user",
        resource_id=str(user.id) if user else "anonymous",
        metadata_json={
            "path": getattr(request, "path", ""),
        },
        ip_address=(request.META.get("REMOTE_ADDR") if request else None),
    )
