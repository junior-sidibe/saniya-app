from django.contrib import admin
from .models import Report, StatusHistory

# Register your models here.

admin.site.register([Report, StatusHistory])