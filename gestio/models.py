from django.db import models


class Corredor(models.Model):
    nom = models.CharField(max_length=50)
    cognoms = models.CharField(max_length=100)
    curs = models.CharField(max_length=20)
    dorsal = models.IntegerField()

    def __str__(self):
        return f"{self.nom} {self.cognoms}"


class Inscripcio(models.Model):
    corredor = models.ForeignKey(
        Corredor,
        on_delete=models.CASCADE
    )

    categoria = models.CharField(max_length=50)

    data_inscripcio = models.DateField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.corredor} - {self.categoria}"

# Create your models here.
