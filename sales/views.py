from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from django.db.models import Sum

from .models import Service
from .forms import ServiceForm

from .models import Sale
from .forms import SaleForm

from django.contrib.auth.decorators import login_required
from django.utils import timezone

from .models import CashRegister
from .forms import OpenCashForm
from .forms import CloseCashForm
from django.http import HttpResponse

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

from django.db.models import Sum
from django.db.models import Count


def service_list(request):

    services = Service.objects.all()

    context = {
        'services': services
    }

    return render(
        request,
        'services/list.html',
        context
    )


def service_create(request):

    form = ServiceForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('service_list')

    context = {
        'form': form
    }

    return render(
        request,
        'services/create.html',
        context
    )


def sale_list(request):

    sales = Sale.objects.all().order_by(
        '-created_at'
    )

    context = {
        'sales': sales
    }

    return render(
        request,
        'sales/list.html',
        context
    )

def sale_create(request):

    form = SaleForm(
        request.POST or None
    )

    if form.is_valid():

        sale = form.save()

        return redirect(
            'sale_list'
        )

    return render(

        request,

        'sales/create.html',

        {
            'form': form
        }

    )

#ABRIR CAJA
@login_required
def open_cash(request):

    cash_open = CashRegister.objects.filter(
        status='OPEN'
    ).first()

    if cash_open:
        return redirect('dashboard')

    if request.method == 'POST':

        form = OpenCashForm(request.POST)

        if form.is_valid():

            cash = form.save(commit=False)

            cash.opened_by = request.user

            cash.save()

            return redirect('dashboard')

    else:

        form = OpenCashForm()

    return render(
        request,
        'sales/open_cash.html',
        {
            'form': form
        }
    )

#CERRAR CAJA
@login_required
def close_cash(request):

    cash = get_object_or_404(
        CashRegister,
        status='OPEN'
    )

    sales_total = Sale.objects.aggregate(
        total=Sum('total')
    )['total'] or 0

    expected = cash.opening_amount + sales_total

    if request.method == 'POST':

        form = CloseCashForm(request.POST)

        if form.is_valid():

            cash.expected_amount = expected

            cash.closing_amount = form.cleaned_data[
                'closing_amount'
            ]

            cash.closed_at = timezone.now()

            cash.status = 'CLOSED'

            cash.save()

            return redirect('dashboard')

    else:

        form = CloseCashForm()

    return render(
        request,
        'sales/close_cash.html',
        {
            'cash': cash,
            'sales_total': sales_total,
            'expected': expected,
            'form': form
        }
    )

@login_required
def cash_report_pdf(request):

    cash = CashRegister.objects.order_by(
        '-id'
    ).first()

    if not cash:

        return HttpResponse(
            "No existe cierre de caja."
        )

    response = HttpResponse(
        content_type='application/pdf'
    )

    response[
        'Content-Disposition'
    ] = 'filename="cierre_caja.pdf"'

    doc = SimpleDocTemplate(response)

    styles = getSampleStyleSheet()

    elements = []

    # ====================
    # TITULO
    # ====================

    elements.append(
        Paragraph(
            "REPORTE DE CIERRE DE CAJA",
            styles['Title']
        )
    )

    elements.append(Spacer(1, 20))

    # ====================
    # DATOS CAJA
    # ====================

    elements.append(
        Paragraph(
            f"Caja N° {cash.id}",
            styles['Heading2']
        )
    )

    elements.append(
        Paragraph(
            f"Apertura: {cash.opened_at}",
            styles['Normal']
        )
    )

    elements.append(
        Paragraph(
            f"Cierre: {cash.closed_at}",
            styles['Normal']
        )
    )

    elements.append(
        Paragraph(
            f"Usuario: {cash.opened_by.username}",
            styles['Normal']
        )
    )

    elements.append(Spacer(1, 20))

    # ====================
    # RESUMEN
    # ====================

    difference = (
        cash.closing_amount -
        cash.expected_amount
    )

    summary = [

        ['Monto Inicial', cash.opening_amount],

        ['Monto Esperado', cash.expected_amount],

        ['Monto Contado', cash.closing_amount],

        ['Diferencia', difference],

    ]

    table = Table(summary)

    table.setStyle(
        TableStyle([
            ('GRID',(0,0),(-1,-1),1,colors.black),
            ('BACKGROUND',(0,0),(-1,0),colors.lightgrey),
        ])
    )

    elements.append(table)

    elements.append(Spacer(1,20))

    # ====================
    # METODOS DE PAGO
    # ====================

    payment_data = Sale.objects.values(
        'payment_method'
    ).annotate(
        total=Sum('total')
    )

    payment_table = [
        ['Método', 'Total']
    ]

    for item in payment_data:

        payment_table.append([
            item['payment_method'],
            str(item['total'])
        ])

    table = Table(payment_table)

    table.setStyle(
        TableStyle([
            ('GRID',(0,0),(-1,-1),1,colors.black),
            ('BACKGROUND',(0,0),(-1,0),colors.lightgrey),
        ])
    )

    elements.append(
        Paragraph(
            "Métodos de Pago",
            styles['Heading2']
        )
    )

    elements.append(table)

    elements.append(Spacer(1,20))

    # ====================
    # SERVICIOS
    # ====================

    sales = Sale.objects.select_related(
        'client',
        'barber',
        'service'
    )

    sales_table = [
        [
            'Cliente',
            'Servicio',
            'Barbero',
            'Total'
        ]
    ]

    for sale in sales:

        sales_table.append([

            str(sale.client),

            sale.service.name,

            sale.barber.user.username,

            str(sale.total)

        ])

    table = Table(sales_table)

    table.setStyle(
        TableStyle([
            ('GRID',(0,0),(-1,-1),1,colors.black),
            ('BACKGROUND',(0,0),(-1,0),colors.lightgrey),
        ])
    )

    elements.append(
        Paragraph(
            "Servicios Realizados",
            styles['Heading2']
        )
    )

    elements.append(table)

    # ====================
    # TOP BARBERO
    # ====================

    top_barber = Sale.objects.values(
        'barber__user__username'
    ).annotate(
        total_sales=Count('id'),
        total_amount=Sum('total')
    ).order_by(
        '-total_sales'
    ).first()

    if top_barber:

        elements.append(Spacer(1,20))

        elements.append(
            Paragraph(
                "Top Barbero",
                styles['Heading2']
            )
        )

        elements.append(
            Paragraph(
                f"Nombre: {top_barber['barber__user__username']}",
                styles['Normal']
            )
        )

        elements.append(
            Paragraph(
                f"Cortes: {top_barber['total_sales']}",
                styles['Normal']
            )
        )

        elements.append(
            Paragraph(
                f"Facturación: {top_barber['total_amount']}",
                styles['Normal']
            )
        )

    doc.build(elements)

    return response