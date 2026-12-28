from django.contrib import admin
from .models import Company, Agent, Vehicle

# Register your models here.
admin.site.register(Company)
admin.site.register(Agent)
admin.site.register(Vehicle)