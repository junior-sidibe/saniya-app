from django.contrib import admin

from .models import CollectionZone, Commune, Quartier
# Register your models here.
admin.site.register(Commune)
admin.site.register(Quartier)
admin.site.register(CollectionZone)