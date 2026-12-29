from django.db import models

# Create your models here.


class TreatmentCenter(models.Model):  #centre de traitement
    class Type(models.TextChoices):
        TRANSFER = 'TRANSFERT', 'Transfert'
        TREATMENT = 'TRAITEMENT', 'Traitement'

    name = models.CharField(max_length=150, unique=True)
    center_type = models.CharField(max_length=20, choices=Type.choices)
    address = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class WasteReception(models.Model):
    center = models.ForeignKey(TreatmentCenter, on_delete=models.PROTECT)
    waste_type = models.ForeignKey('waste.WasteType', on_delete=models.PROTECT)
    collection = models.ForeignKey('collection.Collection', null=True,
                                   blank=True, on_delete=models.SET_NULL)
    quantity_kg = models.DecimalField(max_digits=10, decimal_places=2)
    treatment = models.CharField(max_length=50, blank=True)
    received_at = models.DateTimeField(auto_now_add=True)