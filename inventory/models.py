from django.db import models
from garages.models import Garage

class SparePart(models.Model):
    garage = models.ForeignKey(
        Garage,
        on_delete=models.CASCADE,
        related_name='spare_parts'
    )

    name = models.CharField(max_length=150)
    brand = models.CharField(max_length=100, blank=True)
    quantity = models.PositiveIntegerField()
    min_stock = models.PositiveIntegerField(default=5)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    created_at = models.DateTimeField(auto_now_add=True)

    def low_stock(self):
        return self.quantity <= self.min_stock

    def __str__(self):
        return self.name



