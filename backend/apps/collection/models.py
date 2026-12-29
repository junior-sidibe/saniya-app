from django.db import models

# Create your models here.
from django.conf import settings



class Collection(models.Model):  # Collecte
    class Status(models.TextChoices):
        PLANNED = 'PLANIFIEE', 'Planifiée'
        IN_PROGRESS = 'EN_COURS', 'En cours'
        DONE = 'TERMINEE', 'Terminée'
        CANCELLED = 'ANNULEE', 'Annulée'

    company = models.ForeignKey('companies.Company', on_delete=models.PROTECT)
    scheduled_at = models.DateTimeField()
    status = models.CharField(max_length=20, choices=Status.choices,
                              default=Status.PLANNED)
    observation = models.TextField(blank=True)
    agents = models.ManyToManyField('companies.Agent', through='Assignment')
    vehicles = models.ManyToManyField('companies.Vehicle')


    def __str__(self):
            return f'Collecte n° {self.pk} du {self.scheduled_at:%d/%m/%Y}'


class Assignment(models.Model):  # Affectation
    collection = models.ForeignKey(Collection, on_delete=models.CASCADE)
    agent = models.ForeignKey('companies.Agent', on_delete=models.PROTECT)
    assigned_at = models.DateTimeField(auto_now_add=True)


class Intervention(models.Model):
    class Status(models.TextChoices):
        PLANNED = 'PLANIFIEE', 'Planifiée'
        IN_PROGRESS = 'EN_COURS', 'En cours'
        TO_VALIDATE = 'A_VALIDER', 'À valider'
        VALIDATED = 'VALIDEE', 'Validée'
        REFUSED = 'REFUSEE', 'Refusée'

    collection = models.ForeignKey(Collection, on_delete=models.CASCADE,
                                   related_name='interventions')
    report = models.ForeignKey('reports.Report', on_delete=models.PROTECT,
                               related_name='interventions')
    status = models.CharField(max_length=20, choices=Status.choices,
                              default=Status.PLANNED)
    observation = models.TextField(blank=True)
    started_at = models.DateTimeField(null=True, blank=True)
    finished_at = models.DateTimeField(null=True, blank=True)
    validated_at = models.DateTimeField(null=True, blank=True)
    validator = models.ForeignKey(settings.AUTH_USER_MODEL, null=True,
                                  blank=True, on_delete=models.SET_NULL)