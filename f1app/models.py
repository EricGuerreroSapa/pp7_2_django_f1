from django.db import models

# Create your models here.

class Escuderia(models.Model):
    nombre = models.CharField(max_length=100)
    director = models.CharField(max_length=100)
    any_fundacion = models.IntegerField()

    def __str__(self):
        return f"{self.nombre} ({self.any_fundacion})"


class Piloto(models.Model):
    nombre = models.CharField(max_length=100)
    escuderia = models.ForeignKey(
        Escuderia,
        on_delete=models.CASCADE,
        related_name="pilotos"
    )

    def __str__(self):
        return self.nombre
