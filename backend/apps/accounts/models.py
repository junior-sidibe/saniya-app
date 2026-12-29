from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models

# Create your models here.



class Role(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("L'email est obligatoire")
        user = self.model(email=self.normalize_email(email), **extra_fields)
        user.set_password(password)  # mot de passe haché
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)


class User(AbstractUser):
    username = None  # on se connecte avec l'email
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    roles = models.ManyToManyField(Role, blank=True, related_name='users')

    company = models.ForeignKey('companies.Company', on_delete=models.SET_NULL, # designe quelle responsable travail pour tel entreprise 
                                null=True, blank=True, related_name='managers')

    supervised_commune = models.ForeignKey(  # pour superviser les communes 
        'geography.Commune', on_delete=models.SET_NULL,
        null=True, blank=True, related_name='supervisors')

    treatment_center = models.ForeignKey(
        'recycling.TreatmentCenter', on_delete=models.SET_NULL,
        null=True, blank=True, related_name='agents')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    objects = UserManager()

    def __str__(self):
        return self.email