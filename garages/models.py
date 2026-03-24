from django.db import models

# Create your models here.
from django.db import models
from accounts.models import User

class Garage(models.Model):
    name = models.CharField(max_length=100)
    
    location = models.CharField(max_length=200)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15,default="nill")
    address = models.TextField(default="Adddress")
    city = models.CharField(max_length=100,default="nill")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
