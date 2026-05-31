from django import forms
from .models import Client

class ClientForm(forms.ModelForm):

    class Meta:

        model = Client

        fields = [
            'full_name',
            'phone',
            'email',
        ]

        widgets = {

            'full_name': forms.TextInput(attrs={
                'class': 'w-full border rounded-xl p-3',
                'placeholder': 'Nombre completo'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'w-full border rounded-xl p-3',
                'placeholder': 'Teléfono'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'w-full border rounded-xl p-3',
                'placeholder': 'Correo electrónico'
            }),

        }