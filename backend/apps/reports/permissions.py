from rest_framework import permissions

class IsManager(permissions.BasePermission): # le responsable
    def has_permission(self, request, view):
        user = request.user
        return(user.is_authenticated and user.company_id is not None and user.roles.filter(name='RESPONSABLE').exists())
        