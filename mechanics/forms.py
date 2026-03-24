from django import forms
from .models import Mechanic
from garages.models import Garage

class MechanicForm(forms.ModelForm):
    class Meta:
        model = Mechanic
        fields = [
            'name',
            'phone',
            'garage',
            'experinse',
            'specialization'
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Enter full name'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Enter phone number'
            }),
            'garage': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500'
            }),
            'experinse': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Years of experience'
            }),
            'specialization': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Engine, Electrical, AC, etc'
            }),
        }
