from django.db import models
from turma.models.base import BaseModel
from turma.models.professor import Professor
from turma.models.account import Turma



class Disciplina(BaseModel):
    nome = models.CharField(max_length=200, verbose_name="Nome da disciplina")
    professor = models.ForeignKey(
        Professor, on_delete=models.SET_NULL, null=True, verbose_name="Professor")
    descricao = models.CharField(max_length=200, verbose_name="Descrição")
    carga_horaria = models.IntegerField(default=0, verbose_name="Carga Horária (horas)")
    turmas = models.ManyToManyField(Turma, verbose_name="Turmas")

    class Meta:
        abstract = False

    def __str__(self):
        return "{} : {} : {} : {} : {}".format(self.nome, self.professor, self.descricao, self.carga_horaria, self.turmas)
