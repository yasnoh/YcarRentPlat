from django.db import models

from django.conf import settings

# Create your models here.

class Car(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = 'available', 'موجود'
        RENTED = 'rented', 'اجاره‌شده'
        MAINTENANCE = 'maintenance', 'در حال تعمیر'

    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    daily_price = models.DecimalField(max_digits=10, decimal_places=2)
    capacity = models.PositiveIntegerField()
    features = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.AVAILABLE
    )
class Rental(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    start_date = models.DateField()
    end_date = models.DateField()