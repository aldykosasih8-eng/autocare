
from django.db import models
from django.contrib.auth.models import User


class Vehicle(models.Model):

    FUEL_CHOICES = [
        ("bensin", "Bensin"),
        ("diesel", "Diesel"),
        ("listrik", "Listrik"),
        ("hybrid", "Hybrid"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="vehicles"
    )

    brand = models.CharField(max_length=100)
    model_name = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    plate_number = models.CharField(max_length=20, unique=True)
    fuel_type = models.CharField(
        max_length=20,
        choices=FUEL_CHOICES
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.brand} {self.model_name} - {self.plate_number}"


class ServiceRecord(models.Model):

    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.CASCADE,
        related_name="service_records"
    )

    service_type = models.CharField(max_length=150)
    service_date = models.DateField()
    odometer = models.PositiveIntegerField()
    cost = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-service_date"]

    def __str__(self):
        return f"{self.service_type} - {self.vehicle}"
