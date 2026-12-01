from django.shortcuts import render

from sistema_escolar.crud import vistas_crud

from .models import Inscripcion

inscripciones = vistas_crud(
    Inscripcion, 'inscripcion', 'Inscripciones',
    (('alumno', 'Alumno'), ('plan', 'Plan de estudios'), ('periodo', 'Periodo'),
     ('fecha', 'Fecha'), ('estatus', 'Estatus')),
    campos=('alumno', 'plan', 'periodo', 'fecha', 'estatus'),
    descripcion='Registra, consulta, modifica o cancela inscripciones '
                '(para cancelar, edita el registro y cambia el estatus).',
    buscar=('periodo', 'alumno__matricula', 'alumno__nombre', 'alumno__apellidos'),
)