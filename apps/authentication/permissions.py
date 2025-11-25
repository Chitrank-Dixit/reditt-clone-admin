"""Custom permissions for authentication and related apps."""

from rest_framework import permissions


class IsAdminOrReadOnly(permissions.BasePermission):
    """Allow read-only for any authenticated user, write only for admins."""
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return request.user and request.user.is_authenticated
        return request.user and request.user.is_authenticated and (
            request.user.is_admin or request.user.is_staff or request.user.is_superuser
        )


class IsOwnerOrAdmin(permissions.BasePermission):
    """Object-level permission: owners can edit, admins can edit any."""
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return request.user and request.user.is_authenticated
        return obj == request.user or (
            request.user.is_admin or request.user.is_staff or request.user.is_superuser
        )
