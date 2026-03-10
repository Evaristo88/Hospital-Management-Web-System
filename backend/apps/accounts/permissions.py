from rest_framework.permissions import BasePermission


class RolePermission(BasePermission):
    """
Role-based permission evaluator.

Views using this class should define `allowed_roles` as a set of role strings.
"""

    def has_permission(self, request, view) -> bool:
        allowed_roles = getattr(view, "allowed_roles", set())
        if not request.user or not request.user.is_authenticated:
            return False
        if not allowed_roles:
            return False
        return request.user.role in allowed_roles
