from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth import get_user_model
from vehicles.models import Vehicle 
from garages.models import Garage

User = get_user_model()


class ServiceType(models.Model):
    """
    Example: Oil Change, General Service, Brake Repair
    """
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    base_price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        help_text="Base service cost"
    )

    def __str__(self):
        return self.name


class Appointment(models.Model):
    """
    Vehicle service appointment
    """

    STATUS_CHOICES = [
        ('booked', 'Booked'),
        ('assigned', 'Assigned'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='appointments'
    )
    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.CASCADE
    )
    service_type = models.ForeignKey(
        ServiceType,
        on_delete=models.CASCADE
    )
    garage=models.ForeignKey(
        Garage,
        default="1",
        on_delete=models.CASCADE
    )
    appointment_date = models.DateField()
    appointment_time = models.TimeField()

    mechanic = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_jobs'
    )
    notes = models.TextField(
        blank=True,
        help_text="Mechanic notes / inspection remarks"
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='booked'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.vehicle.registration_number} - {self.service_type.name}"


