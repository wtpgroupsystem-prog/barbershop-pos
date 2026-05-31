from django.urls import path
from . import views
from .views import (

    service_list,
    service_create,

    sale_list,
    sale_create,

)

urlpatterns = [

    # SERVICIOS

    path(
        '',
        service_list,
        name='service_list'
    ),

    path(
        'create/',
        service_create,
        name='service_create'
    ),

    # POS VENTAS

    path(
        'sales/',
        sale_list,
        name='sale_list'
    ),

    path(
        'sales/create/',
        sale_create,
        name='sale_create'
    ),

path(
    'cash/open/',
    views.open_cash,
    name='open_cash'
),

path(
    'cash/close/',
    views.close_cash,
    name='close_cash'
),

    path(
    'cash-report/',
    views.cash_report_pdf,
    name='cash_report_pdf'
),
]