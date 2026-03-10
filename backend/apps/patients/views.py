from rest_framework import viewsets

from apps.accounts.models import User
from apps.accounts.permissions import RolePermission

from .models import Patient
from .serializers import PatientSerializer


class PatientViewSet(viewsets.ModelViewSet):
    def get_queryset(self):
        user = self.request.user
        base_qs = Patient.objects.all().order_by("last_name")
        # Object-level access control
        if user.role == User.Role.DOCTOR:
            # Doctor: see only patients assigned via appointments
            return base_qs.filter(appointments__doctor=user).distinct()
        elif user.role == User.Role.NURSE:
            # Nurse: see only patients assigned via ward/team (placeholder logic)
            # TODO: Implement actual ward/team assignment model
            return base_qs.none()  # Restrict until assignment model is implemented
        else:
            return base_qs
    
    serializer_class = PatientSerializer
    permission_classes = [RolePermission]
    allowed_roles = {
        User.Role.ADMIN,
        User.Role.DOCTOR,
        User.Role.NURSE,
        User.Role.RECEPTIONIST,
        User.Role.BILLING,
    }
