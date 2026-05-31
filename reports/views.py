from django.shortcuts import render

from sales.models import Sale

from django.db.models import Sum
from django.db.models import Count

from .forms import ReportFilterForm


def report_dashboard(request):

    form = ReportFilterForm(
        request.GET or None
    )

    sales = Sale.objects.all()

    if form.is_valid():

        start = form.cleaned_data.get(
            'start_date'
        )

        end = form.cleaned_data.get(
            'end_date'
        )

        if start:
            sales = sales.filter(
                created_at__date__gte=start
            )

        if end:
            sales = sales.filter(
                created_at__date__lte=end
            )

    # ====================
    # INGRESOS
    # ====================

    total_income = sales.aggregate(
        total=Sum('total')
    )['total'] or 0

    # ====================
    # METODOS DE PAGO
    # ====================

    payment_methods = sales.values(
        'payment_method'
    ).annotate(
        total=Sum('total'),
        quantity=Count('id')
    )

    # ====================
    # SERVICIOS
    # ====================

    top_services = sales.values(
        'service__name'
    ).annotate(
        total_sales=Count('id'),
        amount=Sum('total')
    ).order_by(
        '-total_sales'
    )

    # ====================
    # BARBEROS
    # ====================

    barber_stats = sales.values(
        'barber__user__username'
    ).annotate(
        cuts=Count('id'),
        amount=Sum('total')
    ).order_by(
        '-amount'
    )

    # ====================
    # COMISIONES
    # ====================

    commission_rate = 0.40

    commissions = []

    for barber in barber_stats:

        amount = barber['amount'] or 0

        commissions.append({

            'name':
            barber['barber__user__username'],

            'cuts':
            barber['cuts'],

            'amount':
            amount,

            'commission':
            round(
                float(amount) *
                commission_rate,
                2
            )

        })

    context = {

        'form': form,

        'total_income':
        total_income,

        'payment_methods':
        payment_methods,

        'top_services':
        top_services,

        'commissions':
        commissions,

    }

    return render(
        request,
        'reports/dashboard.html',
        context
    )