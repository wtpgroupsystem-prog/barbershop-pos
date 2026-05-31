from django.contrib import admin

from .models import (
    Service,
    Sale,
    CashRegister
)

admin.site.register(Service)
admin.site.register(Sale)
admin.site.register(CashRegister)