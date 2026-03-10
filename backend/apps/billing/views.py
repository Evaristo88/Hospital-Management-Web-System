from rest_framework import viewsets

from apps.accounts.models import User
from apps.accounts.permissions import RolePermission

from .models import Invoice
from .serializers import InvoiceSerializer


class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.select_related("patient").all()
    serializer_class = InvoiceSerializer
    permission_classes = [RolePermission]
    allowed_roles = {
        User.Role.ADMIN,
        User.Role.BILLING,
        User.Role.AUDITOR,
    }
