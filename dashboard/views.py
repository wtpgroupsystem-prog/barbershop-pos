from django.shortcuts import render

from sales.models import Sale, CashRegister
from barbers.models import Barber
from appointments.models import Appointment

from django.db.models import Sum
from django.db.models import Count
from django.db.models.functions import TruncMonth

import json


def dashboard_home(request):

    # =====================================
    # CAJA ABIERTA
    # =====================================

    cash_open = CashRegister.objects.filter(
        status='OPEN'
    ).first()

    # =====================================
    # TARJETAS PRINCIPALES
    # =====================================

    total_sales = Sale.objects.aggregate(
        total=Sum('total')
    )['total'] or 0

    total_appointments = Appointment.objects.count()

    total_barbers = Barber.objects.count()

    total_services = Sale.objects.count()

    # =====================================
    # VENTAS RECIENTES
    # =====================================

    recent_sales = Sale.objects.select_related(
        'client',
        'service',
        'barber'
    ).order_by(
        '-created_at'
    )[:5]

    # =====================================
    # TOP BARBEROS
    # =====================================

    top_barbers = Sale.objects.values(
        'barber__user__username'
    ).annotate(
        total_sales=Count('id')
    ).order_by(
        '-total_sales'
    )[:5]

    # =====================================
    # MÉTODOS DE PAGO
    # =====================================

    payment_data = Sale.objects.values(
        'payment_method'
    ).annotate(
        total=Count('id')
    )

    payment_labels = json.dumps([
        item['payment_method']
        for item in payment_data
    ])

    payment_totals = json.dumps([
        item['total']
        for item in payment_data
    ])

    # =====================================
    # VENTAS MENSUALES
    # =====================================

    monthly_sales = Sale.objects.annotate(
        month=TruncMonth('created_at')
    ).values(
        'month'
    ).annotate(
        total=Sum('total')
    ).order_by(
        'month'
    )

    monthly_labels = json.dumps([
        item['month'].strftime('%B')
        for item in monthly_sales
        if item['month']
    ])

    monthly_totals = json.dumps([
        float(item['total'])
        for item in monthly_sales
        if item['total']
    ])

    # =====================================
    # CONTEXTO
    # =====================================

    context = {

        # Caja
        'cash_open': cash_open,

        # Tarjetas
        'total_sales': total_sales,
        'total_appointments': total_appointments,
        'total_barbers': total_barbers,
        'total_services': total_services,

        # Ventas
        'recent_sales': recent_sales,

        # Ranking
        'top_barbers': top_barbers,

        # Gráfico pagos
        'payment_labels': payment_labels,
        'payment_totals': payment_totals,

        # Gráfico mensual
        'monthly_labels': monthly_labels,
        'monthly_totals': monthly_totals,
    }

    return render(
        request,
        'dashboard/index.html',
        context
    )
