
from django.contrib import admin
from .models import Vehicle, ServiceRecord


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = (
        "brand",
        "model_name",
        "year",
        "plate_number",
        "fuel_type",
        "user",
    )

    search_fields = ("brand", "model_name", "plate_number")


@admin.register(ServiceRecord)
class ServiceRecordAdmin(admin.ModelAdmin):
    list_display = (
        "vehicle",
        "service_type",
        "service_date",
        "odometer",
        "cost",
    )
