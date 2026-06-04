from django import forms
from .models import Corredor, Inscripcio


class CorredorForm(forms.ModelForm):
    class Meta:
        model = Corredor
        fields = ['nom', 'cognoms', 'curs', 'dorsal']


class InscripcioForm(forms.ModelForm):
    class Meta:
        model = Inscripcio
        fields = ['corredor', 'categoria']