from django.urls import path
from .views import add_vehicle, view_vehicles

urlpatterns = [
    path('add-vehicle/', add_vehicle, name='add_vehicle'),
    path('my-vehicles/', view_vehicles, name='view_vehicles'),
]
