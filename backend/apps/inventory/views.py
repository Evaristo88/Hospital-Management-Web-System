from rest_framework import viewsets

from apps.accounts.models import User
from apps.accounts.permissions import RolePermission

from .models import MedicationStock
from .serializers import MedicationStockSerializer


class MedicationStockViewSet(viewsets.ModelViewSet):
    queryset = MedicationStock.objects.all().order_by("name")
    serializer_class = MedicationStockSerializer
    permission_classes = [RolePermission]
    allowed_roles = {
        User.Role.ADMIN,
        User.Role.PHARMACIST,
        User.Role.AUDITOR,
    }
