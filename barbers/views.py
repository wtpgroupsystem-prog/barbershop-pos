from django.shortcuts import render, redirect

from .models import Barber
from .forms import BarberForm


def barber_list(request):

    barbers = Barber.objects.all()

    context = {
        'barbers': barbers
    }

    return render(
        request,
        'barbers/list.html',
        context
    )


def barber_create(request):

    form = BarberForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('barber_list')

    context = {
        'form': form
    }

    return render(
        request,
        'barbers/create.html',
        context
    )