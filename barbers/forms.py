from django import forms

from .models import Barber


class BarberForm(forms.ModelForm):

    class Meta:

        model = Barber

        fields = [
            'user',
            'phone',
            'specialty',
            'commission_percentage',
            'is_active',
        ]

        widgets = {

            'user': forms.Select(attrs={
                'class': 'w-full border rounded-xl p-3'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'w-full border rounded-xl p-3'
            }),

            'specialty': forms.TextInput(attrs={
                'class': 'w-full border rounded-xl p-3'
            }),

            'commission_percentage': forms.NumberInput(attrs={
                'class': 'w-full border rounded-xl p-3'
            }),

            'is_active': forms.CheckboxInput(attrs={
                'class': 'h-5 w-5'
            }),

        }