from django.urls import path
from .views import book_service,customer_appointments
from .views import  update_service_status,view_book_service,mechanic_assigned_appointments
urlpatterns = [
    path('book-service/', book_service, name='book_service'),
   
   
    path(
        'mechanic/update-status/<int:appointment_id>/',
        update_service_status,
        name='update_service_status'
    ),
    path("view-book-service",view_book_service,name="view_book_service"),
      path(
        'mechanic/appointments/',
        mechanic_assigned_appointments,
        name='mechanic_assigned_appointments'
    ),
    path("my-appointments/", customer_appointments, name="customer_appointments"),
]
