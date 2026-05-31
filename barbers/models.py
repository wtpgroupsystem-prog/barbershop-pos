from django.db import models
from django.contrib.auth.models import User


class Barber(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='barber_profile'
    )

    phone = models.CharField(
        max_length=20
    )

    specialty = models.CharField(
        max_length=200,
        blank=True
    )

    commission_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=40.00
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.user.get_full_name() or self.user.username