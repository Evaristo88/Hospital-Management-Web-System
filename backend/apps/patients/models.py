from django.db import models

from apps.common.models import TimeStampedModel


class Patient(TimeStampedModel):
    """Core patient profile used across EHR, billing, labs, and pharmacy."""

    mrn = models.CharField(max_length=32, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    sex = models.CharField(max_length=20)
    phone = models.CharField(max_length=32, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    emergency_contact = models.CharField(max_length=255, blank=True)
    insurance_policy_number = models.CharField(max_length=128, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return f"{self.mrn} - {self.first_name} {self.last_name}"
