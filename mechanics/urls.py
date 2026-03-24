from django.urls import path
from . import views

urlpatterns = [
path(
    'mechanic_additional_detail',
    views.mechanic_additional_detail,
    name='mechanic_additional_detail'
),
]
