from django.db import models
from django.conf import settings

# Create your models here.
class Company(models.Model): #Entreprise de collecte
    name=models.CharField(max_length=150, unique=True)
    address=models.CharField(max_length=255)
    phone=models.CharField(max_length=20)
    email=models.CharField(unique=True)

    def __str__(self):
        return self.name

class Agent(models.Model):
        user = models.OneToOneField(settings.AUTH_USER_MODEL,
                                on_delete=models.CASCADE, primary_key=True)
        company = models.ForeignKey(Company, on_delete=models.PROTECT,
                                related_name='agents')
        badge_number = models.CharField(max_length=30, unique=True)  # matricule
        is_available = models.BooleanField(default=True)
        

        def __str__(self):
         return f'{self.badge_number} - {self.user}'

class Vehicle(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = 'DISPONIBLE', 'Disponible'
        BROKEN = 'EN PANNE' ' En panne'

    company = models.ForeignKey(Company, on_delete=models.PROTECT, related_name= 'vehicules')
    plate_number =models.CharField(max_length=20, unique=True) #L'immatriculation
    vehicle_type= models.CharField(max_length=50)
    status = models.CharField(max_length=20, choices=Status.choices,
                              default=Status.AVAILABLE)

class Meta:
    verbose_name = 'entreprise'
    verbose_name_plural = 'entreprises'

    def __str__(self):
        return self.plate_number
        