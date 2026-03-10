from django.db import models

from apps.common.models import TimeStampedModel


class MedicationStock(TimeStampedModel):
    item_code = models.CharField(max_length=64, unique=True)
    name = models.CharField(max_length=255)
    quantity_on_hand = models.IntegerField(default=0)
    reorder_level = models.IntegerField(default=20)
    location = models.CharField(max_length=128, blank=True)
    barcode = models.CharField(max_length=128, blank=True)
