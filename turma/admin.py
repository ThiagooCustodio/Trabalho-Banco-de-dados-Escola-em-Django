from django.contrib import admin
from .models import Turma, Aluno, Professor, Disciplina

# Register your models here.
admin.site.register(Turma)
admin.site.register(Aluno)
admin.site.register(Professor)
admin.site.register(Disciplina)
