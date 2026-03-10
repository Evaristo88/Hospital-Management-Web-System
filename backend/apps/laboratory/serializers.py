from rest_framework import serializers

from .models import LabOrder


class LabOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabOrder
        fields = "__all__"
        read_only_fields = ("created_at", "updated_at")
