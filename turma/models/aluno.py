from django.db import models
from turma.models.base import BaseModel
from turma.models.account import Turma


class Aluno(BaseModel):
    nome = models.CharField(max_length=200, verbose_name="Nome do aluno")
    turma = models.ForeignKey(
        Turma, on_delete=models.CASCADE, verbose_name="Turma")
    data_nascimento = models.DateField(verbose_name="Data de Nascimento", null=True, blank=True)
    cpf = models.CharField(max_length= 11, verbose_name = "CPF")
    endereco = models.CharField(max_length=255, verbose_name="Endereço")

    class Meta:
        abstract = False

    def __str__(self):
        return "{} : {} : {} : {} : {}".format(self.nome, self.turma, self.data_nascimento, self.cpf, self.endereco)
