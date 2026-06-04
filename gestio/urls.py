from django.urls import path
from . import views

urlpatterns = [
    path('', views.inici, name='inici'),

    path('corredors/', views.llista_corredors, name='corredors'),
    path('corredors/nou/', views.afegir_corredor, name='afegir_corredor'),

    path('inscripcions/', views.llista_inscripcions, name='inscripcions'),
    path('inscripcions/nova/', views.afegir_inscripcio, name='afegir_inscripcio'),
]