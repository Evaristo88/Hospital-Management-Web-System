from django.conf import settings
from django.db import models

from apps.common.fields import EncryptedTextField
from apps.common.models import TimeStampedModel
from apps.patients.models import Patient


class ClinicalNote(TimeStampedModel):
    """Encrypted clinical note with strict role-based visibility."""

    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, related_name="clinical_notes")
    authored_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    diagnosis = EncryptedTextField()
    treatment_plan = EncryptedTextField()
    fhir_resource_id = models.CharField(max_length=128, blank=True)
