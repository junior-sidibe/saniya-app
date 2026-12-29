from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Assignment, Collection, Intervention

admin.site.register([Collection, Assignment, Intervention])