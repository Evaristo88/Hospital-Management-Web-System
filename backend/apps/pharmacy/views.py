from rest_framework import viewsets

from apps.accounts.models import User
from apps.accounts.permissions import RolePermission

from .models import Prescription
from .serializers import PrescriptionSerializer


class PrescriptionViewSet(viewsets.ModelViewSet):
    queryset = Prescription.objects.select_related("patient", "prescribed_by").all()
    serializer_class = PrescriptionSerializer
    permission_classes = [RolePermission]
    allowed_roles = {
        User.Role.ADMIN,
        User.Role.DOCTOR,
        User.Role.PHARMACIST,
        User.Role.NURSE,
    }
