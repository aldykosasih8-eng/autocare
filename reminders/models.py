
from django.db import models
from vehicles.models import Vehicle


class ServiceReminder(models.Model):

    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.CASCADE,
        related_name="reminders"
    )

    title = models.CharField(max_length=150)

    description = models.TextField(blank=True)

    due_date = models.DateField()

    due_odometer = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    is_completed = models.BooleanField(default=False)

    notification_sent = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["due_date"]

    def __str__(self):
        return f"{self.title} - {self.vehicle}"
