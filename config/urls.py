from django.contrib import admin
from django.urls import path, include

from dashboard.views import dashboard_home

urlpatterns = [

    path('admin/', admin.site.urls),

    path('', dashboard_home, name='dashboard'),

    path(
        'clients/',
        include('clients.urls')
    ),

    path(
        'appointments/',
        include('appointments.urls')
    ),

    path(
    'barbers/',
    include('barbers.urls')
),

path(
    'services/',
    include('sales.urls')
),

path(
    'sales/',
    include('sales.urls')
),

path(
    'reports/',
    include('reports.urls')
),

]