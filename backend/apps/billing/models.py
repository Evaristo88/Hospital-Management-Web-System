from django.db import models

from apps.common.fields import EncryptedTextField
from apps.common.models import TimeStampedModel
from apps.patients.models import Patient


class Invoice(TimeStampedModel):
    class Status(models.TextChoices):
        DRAFT = "DRAFT", "Draft"
        ISSUED = "ISSUED", "Issued"
        PAID = "PAID", "Paid"
        REJECTED = "REJECTED", "Rejected"

    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, related_name="invoices")
    invoice_number = models.CharField(max_length=64, unique=True)
    insurance_claim_reference = EncryptedTextField(blank=True)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.DRAFT)
