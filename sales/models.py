from decimal import Decimal

from django.db import models
from django.contrib.auth.models import User

from clients.models import Client
from barbers.models import Barber


class Service(models.Model):

    name = models.CharField(
        max_length=100
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    duration = models.PositiveIntegerField(
        help_text="Duración en minutos"
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name


class Sale(models.Model):

    PAYMENT_METHODS = (

        ('mobile_payment', 'Pago Móvil'),
        ('cash_bs', 'Efectivo Bolívares'),
        ('transfer', 'Transferencia'),
        ('debit', 'Tarjeta Débito'),
        ('credit', 'Tarjeta Crédito'),

        ('cash_usd', 'Efectivo Dólar'),
        ('zelle', 'Zelle'),

        ('binance', 'Binance USDT'),
    )

    CURRENCIES = (

        ('BSD', 'Bolívares'),
        ('USD', 'Dólares'),
        ('USDT', 'USDT'),

    )

    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE,
        related_name='sales'
    )

    barber = models.ForeignKey(
        Barber,
        on_delete=models.CASCADE,
        related_name='sales'
    )

    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name='sales'
    )

    total = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        blank=True,
        null=True
    )

    payment_method = models.CharField(
        max_length=30,
        choices=PAYMENT_METHODS
    )

    currency = models.CharField(
        max_length=10,
        choices=CURRENCIES,
        default='USD'
    )

    notes = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def save(self, *args, **kwargs):

        is_new = self.pk is None

        if not self.total:
            self.total = self.service.price

        if self.payment_method in [
            'mobile_payment',
            'cash_bs',
            'transfer',
            'debit',
            'credit'
        ]:
            self.currency = 'BSD'

        elif self.payment_method in [
            'cash_usd',
            'zelle'
        ]:
            self.currency = 'USD'

        elif self.payment_method == 'binance':
            self.currency = 'USDT'

        super().save(*args, **kwargs)

        if is_new:

            cash_register = CashRegister.objects.filter(
                status='OPEN'
            ).first()

            if cash_register:

                cash_register.expected_amount += self.total
                cash_register.save()

    @property
    def barber_commission(self):

        return (
            self.total *
            self.barber.commission_percentage
        ) / Decimal('100')

    def __str__(self):

        return (
            f"Venta #{self.id} - "
            f"{self.client}"
        )


class CashRegister(models.Model):

    STATUS_CHOICES = (
        ('OPEN', 'Abierta'),
        ('CLOSED', 'Cerrada'),
    )

    opened_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    opening_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    expected_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    closing_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='OPEN'
    )

    opened_at = models.DateTimeField(
        auto_now_add=True
    )

    closed_at = models.DateTimeField(
        blank=True,
        null=True
    )

    @property
    def difference(self):

        if self.closing_amount is None:
            return Decimal('0.00')

        return (
            self.closing_amount -
            self.expected_amount
        )

    def __str__(self):

        return (
            f"Caja #{self.id} - "
            f"{self.get_status_display()}"
        )
    

class ExchangeRate(models.Model):

    date = models.DateField(
        unique=True
    )

    usd_rate = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return f"{self.date} - {self.usd_rate}"

class SalePayment(models.Model):

    PAYMENT_METHODS = (

        ('mobile_payment', 'Pago Móvil'),

        ('cash_bs', 'Efectivo BsD'),

        ('transfer', 'Transferencia'),

        ('debit', 'Débito'),

        ('credit', 'Crédito'),

        ('cash_usd', 'Efectivo USD'),

        ('zelle', 'Zelle'),

        ('binance', 'Binance'),

    )

    CURRENCIES = (

        ('BSD', 'Bolívares'),

        ('USD', 'Dólares'),

        ('USDT', 'USDT'),

    )

    sale = models.ForeignKey(

        Sale,

        on_delete=models.CASCADE,

        related_name='payments'
    )

    payment_method = models.CharField(
        max_length=30,
        choices=PAYMENT_METHODS
    )

    currency = models.CharField(
        max_length=10,
        choices=CURRENCIES
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    exchange_rate = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    amount_bsd = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )