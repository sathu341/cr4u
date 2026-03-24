from django.db import models
from garages.models import Garage
from accounts.models import User
# Create your models here.
class Mechanic(models.Model):
    name=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    garage=models.ForeignKey(Garage,related_name="garage_mechanic",on_delete=models.CASCADE)
    mechanics=models.ForeignKey(User, on_delete=models.CASCADE)
    status=models.BooleanField(default=False)
    experinse=models.CharField(max_length=100,default="0")
    specialization=models.CharField(max_length=100,default="engine")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name