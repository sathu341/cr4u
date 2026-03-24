from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class VehicleType(models.Model):
    """
    Example: Car, Bike, SUV, Truck
    """
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Vehicle(models.Model):
    """
    Vehicle registered by customer
    """
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='vehicles'
    )
    vehicle_type = models.ForeignKey(
        VehicleType,
        on_delete=models.CASCADE
    )
    brand = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    registration_number = models.CharField(
        max_length=20,
        unique=True
    )
    mileage = models.PositiveIntegerField(
        help_text="Mileage in kilometers"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.registration_number} - {self.brand} {self.model}"

class Prediction(models.Model):
    vehicle=models.ForeignKey(Vehicle,on_delete=models.CASCADE,related_name="prediction_vehicle")
    Mileage=models.CharField(max_length=100)
    Vehicle_Age=models.CharField(max_length=100)
    Engine_Size=models.CharField(max_length=100)
    Odometer_Reading=models.CharField(max_length=100)
    Insurance_Premium=models.CharField(max_length=100)
    Service_History=models.CharField(max_length=100)
    Accident_History=models.CharField(max_length=100)
    Fuel_Efficiency=models.CharField(max_length=100)
    Last_Service_Year=models.CharField(max_length=100)
    Last_Service_Month=models.CharField(max_length=100)
    Days_Since_Last_Service=models.CharField(max_length=100)
    Warranty_Remaining_Days=models.CharField(max_length=100)
    prediction_text=models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.prediction_text}"