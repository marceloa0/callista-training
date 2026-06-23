from django.db import models


class Demanda(models.Model):
    texto = models.TextField()
    data_chegada = models.DateField()
    orgao_origem = models.CharField(max_length=100)

    def __str__(self):
        return f"Demanda de {self.orgao_origem} ({self.data_chegada})"
