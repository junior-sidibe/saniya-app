from django.db import models

# Create your models here.
from django.conf import settings
from django.db import models


class Report(models.Model):  # Signalement
    class Status(models.TextChoices):
        PENDING = 'EN_ATTENTE', 'En attente'
        VALIDATED = 'VALIDE', 'Validé'
        ASSIGNED = 'AFFECTE', 'Affecté'
        IN_PROGRESS = 'EN_COURS', 'En cours'
        RESOLVED = 'RESOLU', 'Résolu'
        REJECTED = 'REJETE', 'Rejeté'

    description = models.TextField()
    photo = models.ImageField(upload_to='reports/', blank=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    status = models.CharField(max_length=20, choices=Status.choices,
                              default=Status.PENDING)
    rejection_reason = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL,
                               on_delete=models.PROTECT, related_name='reports')
    waste_type = models.ForeignKey('waste.WasteType', on_delete=models.PROTECT)
    quartier = models.ForeignKey('geography.Quartier', on_delete=models.PROTECT)

    def save(self, *args, **kwargs):
        old = (Report.objects.filter(pk=self.pk)
               .values_list('status', flat=True).first())
        super().save(*args, **kwargs)
        if old != self.status:
            StatusHistory.objects.create(report=self, old_status=old or '',
                                         new_status=self.status)

    def __str__(self):
        return f'Signalement {self.pk} - {self.get_status_display()}'


class StatusHistory(models.Model):
    report = models.ForeignKey(Report, on_delete=models.CASCADE,
                               related_name='history')
    old_status = models.CharField(max_length=20, blank=True)
    new_status = models.CharField(max_length=20)
    changed_at = models.DateTimeField(auto_now_add=True)