
from django.db import models

from vehicles.models import Vehicle
from appointments.models import ServiceType
from django.contrib.auth import get_user_model
User = get_user_model()

class ServiceHistory(models.Model):
    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.CASCADE,
        related_name='service_history'
    )
    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='service_history'
    )
    mechanic = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='mechanic_service_history'
    )
    service_type = models.ForeignKey(
        ServiceType,
        on_delete=models.CASCADE
    )
    service_date = models.DateField(auto_now_add=True)

    service_cost = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    notes = models.TextField(
        blank=True,
        help_text="Mechanic notes / remarks"
    )

    def __str__(self):
        return f"{self.vehicle.registration_number} - {self.service_type.name}"
