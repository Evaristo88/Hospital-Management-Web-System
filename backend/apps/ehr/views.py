from rest_framework import viewsets

from apps.accounts.models import User
from apps.accounts.permissions import RolePermission

from .models import ClinicalNote
from .serializers import ClinicalNoteSerializer


class ClinicalNoteViewSet(viewsets.ModelViewSet):
    queryset = ClinicalNote.objects.select_related("patient", "authored_by").all()
    serializer_class = ClinicalNoteSerializer
    permission_classes = [RolePermission]
    allowed_roles = {
        User.Role.ADMIN,
        User.Role.DOCTOR,
        User.Role.NURSE,
    }
