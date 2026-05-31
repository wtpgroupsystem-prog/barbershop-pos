from django import forms

from .models import Appointment


class AppointmentForm(forms.ModelForm):

    class Meta:

        model = Appointment

        fields = [
            'client',
            'barber',
            'service',
            'appointment_date',
            'appointment_time',
            'status',
            'notes',
        ]

        widgets = {

            'client': forms.Select(attrs={
                'class': 'w-full border rounded-xl p-3'
            }),

            'barber': forms.Select(attrs={
                'class': 'w-full border rounded-xl p-3'
            }),

            'service': forms.Select(attrs={
                'class': 'w-full border rounded-xl p-3'
            }),

            'appointment_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full border rounded-xl p-3'
            }),

            'appointment_time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'w-full border rounded-xl p-3'
            }),

            'status': forms.Select(attrs={
                'class': 'w-full border rounded-xl p-3'
            }),

            'notes': forms.Textarea(attrs={
                'class': 'w-full border rounded-xl p-3',
                'rows': 4
            }),

        }

    def clean(self):

        cleaned_data = super().clean()

        barber = cleaned_data.get('barber')

        appointment_date = cleaned_data.get(
            'appointment_date'
        )

        appointment_time = cleaned_data.get(
            'appointment_time'
        )

        if barber and appointment_date and appointment_time:

            appointment_exists = Appointment.objects.filter(
                barber=barber,
                appointment_date=appointment_date,
                appointment_time=appointment_time
            ).exists()

            if appointment_exists:

                raise forms.ValidationError(
                    'Este barbero ya tiene una cita asignada en ese horario.'
                )

        return cleaned_data