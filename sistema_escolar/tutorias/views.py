from django.shortcuts import render

from sistema_escolar.crud import vistas_crud

from .models import Tutoria

tutorias = vistas_crud(
    Tutoria, 'tutorias', 'Tutorías',
    (('alumno', 'Alumno'), ('tutor', 'Tutor'), ('fecha', 'Fecha'),
     ('tema', 'Tema'), ('estatus', 'Estatus')),
    campos=('alumno', 'tutor', 'fecha', 'tema', 'observaciones', 'estatus'),
    descripcion='Acompañamiento y orientación a los estudiantes durante su formación académica.',
    buscar=('tema', 'alumno__matricula', 'alumno__nombre', 'alumno__apellidos', 'tutor__nombre'),
)