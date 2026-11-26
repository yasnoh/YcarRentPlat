from django.db import models
from django.conf import settings


# Create your models here.

class City(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام شهر")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "شهر"
        verbose_name_plural = "شهرها"


class Car(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = 'available', 'موجود'
        RENTED = 'rented', 'اجاره‌شده'
        MAINTENANCE = 'maintenance', 'در حال تعمیر'

    brand = models.CharField(max_length=100, verbose_name="برند")
    model = models.CharField(max_length=100, verbose_name="مدل")
    year = models.PositiveIntegerField(verbose_name="سال ساخت")
    daily_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="قیمت روزانه")
    capacity = models.PositiveIntegerField(verbose_name="ظرفیت")
    features = models.TextField(blank=True, verbose_name="امکانات")
    # این خط جدید است: اتصال خودرو به شهر
    city = models.ForeignKey(City, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="شهر")

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.AVAILABLE,
        verbose_name="وضعیت"
    )

    def __str__(self):
        return f"{self.brand} {self.model}"


class Rental(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'در انتظار تأیید'
        APPROVED = 'approved', 'تأیید شده'
        REJECTED = 'rejected', 'رد شده'
        CANCELED = 'canceled', 'لغو شده توسط کاربر'
        COMPLETED = 'completed', 'تکمیل شده'

    car = models.ForeignKey(Car, on_delete=models.CASCADE, verbose_name="خودرو")
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        verbose_name="کاربر"
    )
    start_date = models.DateField(verbose_name="تاریخ شروع")
    end_date = models.DateField(verbose_name="تاریخ پایان")
    total_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="قیمت کل")
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        verbose_name="وضعیت"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ثبت")

    def __str__(self):
        return f"{self.car.brand} {self.car.model} - {self.user}"