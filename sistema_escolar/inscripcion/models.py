from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

from alumnos.models import Alumno
from catalogos.models import Plan


class Inscripcion(models.Model):
    ESTATUS = [('ACTIVA', 'Activa'), ('CANCELADA', 'Cancelada')]

    alumno = models.ForeignKey(Alumno, on_delete=models.PROTECT)
    plan = models.ForeignKey(Plan, on_delete=models.PROTECT)
    periodo = models.CharField(max_length=10, help_text='Ejemplo: 2026-A')
    fecha = models.DateField(default=timezone.localdate)
    estatus = models.CharField(max_length=10, choices=ESTATUS, default='ACTIVA')

    class Meta:
        verbose_name_plural = 'Inscripciones'
        constraints = [
            models.UniqueConstraint(fields=['alumno', 'periodo'],
                                    name='inscripcion_unica_por_periodo'),
        ]

    def clean(self):
        if self.alumno_id and self.plan_id and self.plan.carrera_id != self.alumno.carrera_id:
            raise ValidationError('El plan de estudios no pertenece a la carrera del alumno.')

    def __str__(self):
        return f'{self.alumno} · {self.periodo}'