from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render

from catalogos.forms import CarreraForm
from catalogos.models import Carrera, Plan
from sistema_escolar.crud import vistas_crud


@login_required
def inicio(request):
    return render(request, 'catalogos/index.html')


# Carreras 
@login_required
def listarCarreras(request):
    carreras = Carrera.objects.order_by('clave')
    return render(request, 'catalogos/listarCarreras.html', {'carreras': carreras})


@login_required
def crearCarreras(request):
    if request.method == 'POST':
        form = CarreraForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Carrera creada correctamente.')
            return redirect('listarCarreras')
    else:
        form = CarreraForm()
    return render(request, 'catalogos/crearCarrera.html',
                  {'form': form, 'titulo': 'NUEVA CARRERA'})


@login_required
def editarCarreras(request, pk):
    carrera = get_object_or_404(Carrera, pk=pk)
    if request.method == 'POST':
        form = CarreraForm(request.POST, instance=carrera)
        if form.is_valid():
            form.save()
            messages.success(request, 'Carrera actualizada correctamente.')
            return redirect('listarCarreras')
    else:
        form = CarreraForm(instance=carrera)
    return render(request, 'catalogos/crearCarrera.html',
                  {'form': form, 'titulo': 'EDITAR CARRERA'})


@login_required
def eliminarCarreras(request, pk):
    carrera = get_object_or_404(Carrera, pk=pk)
    if request.method == 'POST':
        try:
            carrera.delete()
            messages.success(request, 'Carrera eliminada correctamente.')
        except ProtectedError:
            messages.error(request, 'No se puede eliminar: hay alumnos inscritos en esta carrera.')
        return redirect('listarCarreras')
    return render(request, 'catalogos/eliminarCarrea.html', {'carrera': carrera})


# Planes de estudio (CRUD genérico) 
planes = vistas_crud(
    Plan, 'planes', 'Planes de estudio',
    (('clave', 'Clave'), ('nombre', 'Nombre'), ('carrera', 'Carrera')),
    campos=('clave', 'nombre', 'carrera'),
    buscar=('clave', 'nombre', 'carrera__nombre'),
)