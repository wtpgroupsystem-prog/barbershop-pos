from django import forms

from .models import (
    Service,
    Sale,
    CashRegister
)


class ServiceForm(forms.ModelForm):

    class Meta:

        model = Service

        fields = [
            'name',
            'price',
            'duration',
        ]

        widgets = {

            'name': forms.TextInput(attrs={
                'class': 'w-full border rounded-xl p-3'
            }),

            'price': forms.NumberInput(attrs={
                'class': 'w-full border rounded-xl p-3'
            }),

            'duration': forms.NumberInput(attrs={
                'class': 'w-full border rounded-xl p-3'
            }),

        }


class SaleForm(forms.ModelForm):

    class Meta:

        model = Sale

        fields = [

            'client',
            'barber',
            'service',
            'payment_method',
            'total',
            'notes'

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

            'payment_method': forms.Select(attrs={
                'class': 'w-full border rounded-xl p-3'
            }),

            'total': forms.NumberInput(attrs={
                'class': 'w-full border rounded-xl p-3',
                'step': '0.01'
            }),

            'notes': forms.Textarea(attrs={
                'class': 'w-full border rounded-xl p-3',
                'rows': 3
            }),

        }


class OpenCashForm(forms.ModelForm):

    class Meta:

        model = CashRegister

        fields = [
            'opening_amount'
        ]

        widgets = {

            'opening_amount': forms.NumberInput(attrs={
                'class': 'w-full border rounded-xl p-3'
            })

        }


class CloseCashForm(forms.Form):

    closing_amount = forms.DecimalField(

        max_digits=12,
        decimal_places=2,

        widget=forms.NumberInput(attrs={
            'class': 'w-full border rounded-xl p-3'
        })

    )