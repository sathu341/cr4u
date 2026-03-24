from django import forms
from .models import Appointment

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = [
            'vehicle',
            'service_type',
            'garage',
            'appointment_date',
            'appointment_time',
        ]
        widgets = {
            'vehicle': forms.Select(attrs={
                'class': 'w-full border rounded px-3 py-2'
            }),
            'service_type': forms.Select(attrs={
                'class': 'w-full border rounded px-3 py-2'
            }),
              'garage': forms.Select(attrs={
                'class': 'w-full border rounded px-3 py-2'
            }),
            'appointment_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full border rounded px-3 py-2'
            }),
            'appointment_time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'w-full border rounded px-3 py-2'
            }),
        }
