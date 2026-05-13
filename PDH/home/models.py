from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone

# Create your models here.
class User(AbstractUser):
    ROLE_CHOICES = [
        ('wholesaler', 'Wholesaler'),
        ('retailer', 'Retailer'),
    ]

    organization_name = models.CharField(max_length=255, blank=True)
    drug_license_number = models.CharField(max_length=100, blank=True)
    aadhar_number = models.CharField(max_length=12, blank=True)
    owner_name = models.CharField(max_length=255, blank=True)
    phone_number = models.CharField(max_length=15, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

class Medicines(models.Model):
    TYPES_CHOICES = [
        ('tablets', 'Tablets'),
        ('chewable', 'Chewable'),
        ('effervescent', 'Effervescent'),
        ('coated', 'Coated'),
        ('capsules', 'Capsules'),
        ('odt', 'ODT'),
        ('powders', 'Powders'),
        ('solutions', 'Solutions'),
        ('emulsions', 'Emulsions'),
        ('ointments', 'Ointments'),
        ('creams', 'Creams'),
        ('gels', 'Gels'),
        ('lotions', 'Lotions'),
        ('sprays', 'Sprays'),
        ('inhalers', 'Inhalers'),
        ('nebulizers', 'Nebulizers'),
        ('injections', 'Injections'),
        ('implants', 'Implants'),
        ('ayurvedic', 'Ayurvedic'),
    ]
    med_name = models.CharField(max_length=100)
    med_price = models.FloatField()
    med_is_discontinued = models.BooleanField(default=False)
    med_manufacturer_name = models.CharField(max_length=255)
    med_type = models.CharField(choices=TYPES_CHOICES)
    med_pack_size_label = models.CharField(max_length=255)
    med_short_composition1 = models.CharField(max_length=255)
    med_short_composition2 = models.CharField(max_length=255)

    def __str__(self):
        return self.med_name
    
class PasswordResetOTP(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    is_used = models.BooleanField(default=False)

    def is_expired(self):
        return timezone.now() > self.created_at + timezone.timedelta(minutes=5)