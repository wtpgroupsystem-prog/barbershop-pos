from django.urls import path

from .views import (
    barber_list,
    barber_create
)

urlpatterns = [

    path(
        '',
        barber_list,
        name='barber_list'
    ),

    path(
        'create/',
        barber_create,
        name='barber_create'
    ),

]