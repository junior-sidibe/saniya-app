from django.db import models

# Create your models here.
from django.db import models


class Commune(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    company = models.ForeignKey('companies.Company', on_delete=models.SET_NULL,  # permet de designer l'entreprise qui dessert la commune
                                null=True, blank=True, related_name='communes')

    def __str__(self):
        return self.name


class Quartier(models.Model):  # Quartier
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    commune = models.ForeignKey(Commune, on_delete=models.PROTECT,
                                related_name='quartier')

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['commune', 'name'],
                                    name='unique_quartier_per_commune'),
        ]

    def __str__(self):
        return f'{self.name} ({self.commune})'


class CollectionZone(models.Model):  # ZoneCollecte
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    commune = models.ForeignKey(Commune, on_delete=models.PROTECT,
                                related_name='zones')
    quartier = models.ManyToManyField(Quartier, blank=True,
                                           related_name='zones')

    def __str__(self):
        return self.name