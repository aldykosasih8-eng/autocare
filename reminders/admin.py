
from django.contrib import admin
from .models import ServiceReminder


@admin.register(ServiceReminder)
class ServiceReminderAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "vehicle",
        "due_date",
        "due_odometer",
        "is_completed",
        "notification_sent",
    )

    list_filter = ("is_completed", "notification_sent")

    search_fields = ("title", "vehicle__plate_number")
