from django import forms
from .models import Vehicle

class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = [
            'vehicle_type',
            'brand',
            'model',
            'registration_number',
            'mileage'
        ]

        widgets = {
            'vehicle_type': forms.Select(attrs={
                'class': 'w-full border rounded px-3 py-2'
            }),
            'brand': forms.TextInput(attrs={
                'class': 'w-full border rounded px-3 py-2'
            }),
            'model': forms.TextInput(attrs={
                'class': 'w-full border rounded px-3 py-2'
            }),
            'registration_number': forms.TextInput(attrs={
                'class': 'w-full border rounded px-3 py-2'
            }),
            'mileage': forms.NumberInput(attrs={
                'class': 'w-full border rounded px-3 py-2'
            }),
        }
