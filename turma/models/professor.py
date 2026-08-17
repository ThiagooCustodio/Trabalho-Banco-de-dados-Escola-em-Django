from django.db import models
from turma.models.base import BaseModel


class Professor(BaseModel):
    nome = models.CharField(max_length=200, verbose_name="Nome do professor")
    cpf = models.CharField(max_length=11, verbose_name="CPF")
    formacao = models.CharField(max_length=200, verbose_name="Formação Acadêmica")
    email = models.EmailField(max_length=200, verbose_name="E-mail",)
    data_contratacao = models.DateField(verbose_name="Data de Contratação", null=True, blank=True)

    class Meta:
        abstract = False

    def __str__(self):
        return "{} : {} : {} : {} : {}".format(self.nome, self.cpf, self.formacao, self.email, self.data_contratacao)