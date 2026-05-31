from django.db import models

from clients.models import Client
from barbers.models import Barber
from sales.models import Service

class Appointment(models.Model):

    STATUS_CHOICES = (
        ('pending', 'Pendiente'),
        ('completed', 'Completada'),
        ('cancelled', 'Cancelada'),
    )

    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE
    )

    barber = models.ForeignKey(
        Barber,
        on_delete=models.CASCADE
    )

    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE
    )

    appointment_date = models.DateField()

    appointment_time = models.TimeField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    notes = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.client} - {self.appointment_date}"
