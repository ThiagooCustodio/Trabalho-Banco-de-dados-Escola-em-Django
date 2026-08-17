from django.contrib.auth.models import User
from django.db import models
from turma.models.base import BaseModel


class Turma(BaseModel):
    responsavel = models.ManyToManyField(User, verbose_name="Responsável")
    nome = models.CharField(max_length=200, verbose_name="Nome da turma")
    valor = models.FloatField(default=0, verbose_name="Valor")
    capacidade_maxima = models.IntegerField(default=0, verbose_name="Capacidade Máxima de Alunos")
    descricao = models.CharField(max_length=200, verbose_name="Descrição")

    class Meta:
        abstract = False

    def __str__(self):
        return "{} : {} : {} : {} : {}".format(self.nome, self.responsavel, self.valor, self.capacidade_maxima, self.descricao)
