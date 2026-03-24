from django.urls import path
from .views import add_garage
from . import views
urlpatterns = [
    path('add-garage/', add_garage, name='add_garage'),
    path('manage/', views.manage_garage, name='manage_garage'),
    path('edit/<int:garage_id>/', views.manage_garage, name='edit_garage'),
    path('delete/<int:garage_id>/', views.delete_garage, name='delete_garage'),
     path('reports/', views.reports_analytics, name='reports_analytics'),
]
