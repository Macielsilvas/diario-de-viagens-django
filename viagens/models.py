from django.db import models

class Viagem(models.Model):

    CONTINENTES = [
        ('America', 'América'),
        ('Europa', 'Europa'),
        ('Asia', 'Ásia'),
        ('Africa', 'África'),
        ('Oceania', 'Oceania'),
        ('Antartida', 'Antártida'),
    ]

    destino = models.CharField(max_length=100)
    continente = models.CharField(max_length=20, choices=CONTINENTES)
    dias = models.PositiveIntegerField()
    descricao = models.TextField()
    favorita = models.BooleanField(default=False)

    def __str__(self):
        return self.destino