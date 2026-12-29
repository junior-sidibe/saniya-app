from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Role, User

# Register your models here.



@admin.register(User)
class CustomUserAdmin(UserAdmin):
    ordering = ['email']
    list_display = ['email', 'first_name', 'last_name', 'is_active']
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Profil', {'fields': ('first_name', 'last_name', 'phone', 'roles', 'company', 'supervised_commune', 'treatment_center')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser')}),
    )
    add_fieldsets = (
        (None, {'fields': ('email', 'first_name', 'last_name',
                           'password1', 'password2')}),
    )


admin.site.register(Role)