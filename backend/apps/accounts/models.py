from django.contrib.auth.models import AbstractUser
from django.db import models

from apps.common.fields import EncryptedTextField
from apps.common.models import TimeStampedModel


class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "System Administrator"
        DOCTOR = "DOCTOR", "Doctor"
        NURSE = "NURSE", "Nurse"
        PHARMACIST = "PHARMACIST", "Pharmacist"
        LAB_TECH = "LAB_TECH", "Laboratory Technician"
        BILLING = "BILLING", "Billing Clerk"
        RECEPTIONIST = "RECEPTIONIST", "Receptionist"
        AUDITOR = "AUDITOR", "Compliance Auditor"

    role = models.CharField(max_length=20, choices=Role.choices)
    mfa_enabled = models.BooleanField(default=True)
    must_rotate_password = models.BooleanField(default=True)

    def __str__(self) -> str:
        return f"{self.username} ({self.role})"


class UserMFASecret(TimeStampedModel):
    """Encrypted per-user TOTP secret; one active row per user."""

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="mfa_secret")
    totp_secret = EncryptedTextField()
    is_verified = models.BooleanField(default=False)

    def __str__(self) -> str:
        user = self.user if hasattr(self.user, 'username') else None
        username = user.username if user else 'unknown'
        return f"MFA<{username}> verified={self.is_verified}"
