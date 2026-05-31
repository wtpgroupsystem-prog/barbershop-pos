from django.shortcuts import render, redirect

from .models import Appointment
from .forms import AppointmentForm


def appointment_list(request):

    appointments = Appointment.objects.all().order_by(
        'appointment_date',
        'appointment_time'
    )

    context = {
        'appointments': appointments
    }

    return render(
        request,
        'appointments/list.html',
        context
    )


def appointment_create(request):

    form = AppointmentForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('appointment_list')

    context = {
        'form': form
    }

    return render(
        request,
        'appointments/create.html',
        context
    )

def appointment_calendar(request):

    appointments = Appointment.objects.all()

    events = []

    for appointment in appointments:

        events.append({

            'title': f'{appointment.client} - {appointment.service}',

            'start': f'{appointment.appointment_date}T{appointment.appointment_time}',

        })

    context = {
        'events': events
    }

    return render(
        request,
        'appointments/calendar.html',
        context
    )