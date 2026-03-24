from django import forms
from .models import Garage

class GarageForm(forms.ModelForm):
    class Meta:
        model = Garage
        fields = ['name', 'address', 'city', 'phone']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded'
            }),
            'address': forms.Textarea(attrs={
                'class': 'w-full p-2 border rounded',
                'rows': 3
            }),
            'city': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded'
            }),
        }
