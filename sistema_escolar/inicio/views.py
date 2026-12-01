
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from alumnos.models import Alumno
from catalogos.models import Carrera
from inscripcion.models import Inscripcion
from tutorias.models import Tutoria
from usuarios.models import Usuario


@login_required
def pagina_principal(request):
    tarjetas = [
        {'titulo': 'Carreras', 'total': Carrera.objects.count(),
         'icono': 'fa-book', 'url': 'listarCarreras'},
        {'titulo': 'Alumnos', 'total': Alumno.objects.count(),
         'icono': 'fa-user-graduate', 'url': 'alumnos'},
        {'titulo': 'Usuarios', 'total': Usuario.objects.count(),
         'icono': 'fa-users', 'url': 'usuarios'},
        {'titulo': 'Inscripciones activas',
         'total': Inscripcion.objects.filter(estatus='ACTIVA').count(),
         'icono': 'fa-clipboard-list', 'url': 'inscripcion'},
        {'titulo': 'Tutorías programadas',
         'total': Tutoria.objects.filter(estatus='PROGRAMADA').count(),
         'icono': 'fa-chalkboard-teacher', 'url': 'tutorias'},
    ]
    return render(request, 'inicio/index.html', {'tarjetas': tarjetas})