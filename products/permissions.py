from rest_framework.permissions import BasePermission


class IsVendor(BasePermission):

    message = "Only vendors are allowed to perform this action."

    def has_permission(self, request, view):

        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role == "vendor"
        )