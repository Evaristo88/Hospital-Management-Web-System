from rest_framework import viewsets

from apps.accounts.models import User
from apps.accounts.permissions import RolePermission

from .models import Appointment
from .serializers import AppointmentSerializer


class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.select_related("patient", "doctor").all()
    serializer_class = AppointmentSerializer
    permission_classes = [RolePermission]
    allowed_roles = {
        User.Role.ADMIN,
        User.Role.DOCTOR,
        User.Role.NURSE,
        User.Role.RECEPTIONIST,
    }
