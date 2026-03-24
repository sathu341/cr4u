from django.urls import path
from .views import *

urlpatterns = [
    path('', inventory_manage, name='inventory_manage'),
    path('edit/<int:part_id>/', edit_spare_part, name='edit_spare_part'),
    path('delete/<int:part_id>/', delete_spare_part, name='delete_spare_part'),
]
