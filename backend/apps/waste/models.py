from django.db import models

# Create your models here.
from django.db import models


class WasteType(models.Model):  # TypeDechet
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name