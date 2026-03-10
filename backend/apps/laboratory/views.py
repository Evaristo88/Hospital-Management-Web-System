from rest_framework import viewsets

from apps.accounts.models import User
from apps.accounts.permissions import RolePermission

from .models import LabOrder
from .serializers import LabOrderSerializer


class LabOrderViewSet(viewsets.ModelViewSet):
    queryset = LabOrder.objects.select_related("patient", "ordered_by").all()
    serializer_class = LabOrderSerializer
    permission_classes = [RolePermission]
    allowed_roles = {
        User.Role.ADMIN,
        User.Role.DOCTOR,
        User.Role.LAB_TECH,
        User.Role.NURSE,
    }
