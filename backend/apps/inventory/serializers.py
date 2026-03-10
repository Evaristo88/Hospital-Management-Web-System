from rest_framework import serializers

from .models import MedicationStock


class MedicationStockSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicationStock
        fields = "__all__"
        read_only_fields = ("created_at", "updated_at")
