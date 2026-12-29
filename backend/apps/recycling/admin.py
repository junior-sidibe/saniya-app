from django.contrib import admin

# Register your models here.
from .models import TreatmentCenter, WasteReception

admin.site.register([TreatmentCenter, WasteReception])