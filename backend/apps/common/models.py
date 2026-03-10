from django.db import models


class TimeStampedModel(models.Model):
    """Immutable creation timestamp and mutable update timestamp for all entities."""

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
