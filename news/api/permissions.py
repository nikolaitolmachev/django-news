from rest_framework import permissions


class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        # Staff can do anything
        if request.user and request.user.is_staff:
            return True
        # For update/delete — pass through, ownership checked in has_object_permission
        if view.action in ('update', 'partial_update', 'destroy'):
            return bool(request.user and request.user.is_authenticated)
        # For create — staff only
        return False

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        # Staff can edit anything; author can edit their own
        if request.user and request.user.is_staff:
            return True
        return obj.author == request.user


class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        else:
            return obj.author == request.user
