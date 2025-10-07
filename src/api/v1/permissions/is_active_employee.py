from rest_framework import permissions


class IsActiveEmployee(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if not request.user.is_active:
            return False

        if hasattr(request.user,
                   'network_nodes') and request.user.network_nodes.exists():
            return True
        return True

    def has_object_permission(self, request, view, obj):
        if hasattr(obj, 'employees'):
            return obj.employees.filter(id=request.user.id).exists()

        return True