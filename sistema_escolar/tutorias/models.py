from django.db import models
from django.utils import timezone

from alumnos.models import Alumno
from usuarios.models import Usuario


class Tutoria(models.Model):
    ESTATUS = [
        ('PROGRAMADA', 'Programada'),
        ('REALIZADA', 'Realizada'),
        ('CANCELADA', 'Cancelada'),
    ]

    alumno = models.ForeignKey(Alumno, on_delete=models.PROTECT)
    tutor = models.ForeignKey(Usuario, on_delete=models.PROTECT,
                              limit_choices_to={'activo': True})
    fecha = models.DateField(default=timezone.localdate)
    tema = models.CharField(max_length=150)
    observaciones = models.TextField(blank=True)
    estatus = models.CharField(max_length=10, choices=ESTATUS, default='PROGRAMADA')

    class Meta:
        verbose_name_plural = 'Tutorías'

    def __str__(self):
        return f'{self.alumno} · {self.tema}'