from django.shortcuts import render, redirect
from .models import Corredor, Inscripcio
from .forms import CorredorForm, InscripcioForm


def inici(request):
    return render(request, 'index.html')


def llista_corredors(request):
    corredors = Corredor.objects.all().order_by('cognoms')

    return render(
        request,
        'corredors.html',
        {'corredors': corredors}
    )

def afegir_corredor(request):

    if request.method == 'POST':
        formulari = CorredorForm(request.POST)

        if formulari.is_valid():
            formulari.save()
            return redirect('corredors')

    else:
        formulari = CorredorForm()

    return render(
        request,
        'afegir_corredor.html',
        {'formulari': formulari}
    )


def llista_inscripcions(request):

    inscripcions = Inscripcio.objects.all().order_by('-data_inscripcio')

    return render(
        request,
        'inscripcions.html',
        {'inscripcions': inscripcions}
    )


def afegir_inscripcio(request):

    if request.method == 'POST':
        formulari = InscripcioForm(request.POST)

        if formulari.is_valid():
            formulari.save()
            return redirect('inscripcions')

    else:
        formulari = InscripcioForm()

    return render(
        request,
        'afegir_inscripcio.html',
        {'formulari': formulari}
    )