from django.conf import settings
from django.db import models

from apps.common.models import TimeStampedModel
from apps.patients.models import Patient


class LabOrder(TimeStampedModel):
    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, related_name="lab_orders")
    ordered_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    test_name = models.CharField(max_length=255)
    specimen_type = models.CharField(max_length=255)
    result_summary = models.TextField(blank=True)
    status = models.CharField(max_length=64, default="ORDERED")
    hl7_message_id = models.CharField(max_length=128, blank=True)
