from django.shortcuts import render, redirect

from .models import Client
from .forms import ClientForm


def client_list(request):

    clients = Client.objects.all()

    context = {
        'clients': clients
    }

    return render(
        request,
        'clients/list.html',
        context
    )


def client_create(request):

    form = ClientForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('client_list')

    context = {
        'form': form
    }

    return render(
        request,
        'clients/create.html',
        context
    )

def client_update(request, id):

    client = Client.objects.get(id=id)

    form = ClientForm(
        request.POST or None,
        instance=client
    )

    if form.is_valid():

        form.save()

        return redirect('client_list')

    context = {
        'form': form
    }

    return render(
        request,
        'clients/update.html',
        context
    )


def client_delete(request, id):

    client = Client.objects.get(id=id)

    if request.method == 'POST':

        client.delete()

        return redirect('client_list')

    context = {
        'client': client
    }

    return render(
        request,
        'clients/delete.html',
        context
    )