from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render

from catalogos.forms import AsignarMateriaForm, CarreraForm, MateriaForm, GrupoForm
from catalogos.models import Carrera, Plan, Materia, Grupo
from sistema_escolar.crud import vistas_crud


@login_required
def inicio(request):
    return render(request, 'catalogos/index.html',)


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
    buscar=('clave', 'nombre', 'carrera__nombre'),)

#Materias (CRUD genérico)
@login_required
def listarMaterias(request):
    materias = Materia.objects.order_by('claveMateria')
    return render(request, 'catalogos/listarMaterias.html', {'materias': materias})

@login_required
def agregarMaterias(request):
    if request.method == 'POST':
        form = MateriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Materia agregada correctamente.')
            return redirect('listarMaterias')
    else:
        form = MateriaForm()
    return render(request, 'catalogos/agregarMaterias.html',
                  {'form': form, 'titulo': 'AGREGAR MATERIA'})
    
@login_required
def editarMaterias(request, pk):
    materia = get_object_or_404(Materia, pk=pk)
    if request.method == 'POST':
        form = MateriaForm(request.POST, instance=materia)
        if form.is_valid():
            form.save()
            messages.success(request, 'Materia actualizada correctamente.')
            return redirect('listarMaterias')
    else:
        form = MateriaForm(instance=materia)
    return render(request, 'catalogos/agregarMaterias.html',
                  {'form': form, 'titulo': 'EDITAR MATERIA'})

@login_required
def eliminarMaterias(request, pk):  
    materia = get_object_or_404(Materia, pk=pk)
    if request.method == 'POST':
        try:
            materia.delete()
            messages.success(request, 'Materia eliminada correctamente.')
        except ProtectedError:
            messages.error(request, 'No se puede eliminar: hay alumnos inscritos en esta materia.')
        return redirect('listarMaterias')
    return render(request, 'catalogos/eliminarMaterias.html', {'materia': materia})

@login_required
def asignarMaterias(request, pk):
    materia = get_object_or_404(Materia, pk=pk)
    if request.method == 'POST':
        form = AsignarMateriaForm(request.POST, instance=materia)
        if form.is_valid():
            form.save()
            messages.success(request, 'Grupos actualizados para la materia.')
            return redirect('listarMaterias')
    else:
        form = AsignarMateriaForm(instance=materia)
    return render(request, 'catalogos/asignarMateria.html',
                  {'form': form, 'materia': materia})

@login_required
def grupos(request):
    grupos = (Grupo.objects.select_related('carrera')
              .prefetch_related('materias')
              .order_by('carrera__nombre', 'nombre'))
    return render(request, 'catalogos/listarGrupo.html', {'grupos': grupos})
 
@login_required
def agregarGrupos(request):
    if request.method == 'POST':
        form = GrupoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Grupo agregado correctamente.')
            return redirect('listarGrupos')
    else:
        form = GrupoForm()
    return render(request, 'catalogos/agregarGrupos.html',
                  {'form': form, 'titulo': 'AGREGAR GRUPO'})

@login_required
def editarGrupos(request, pk):
    grupo = get_object_or_404(Grupo, pk=pk)
    if request.method == 'POST':
        form = GrupoForm(request.POST, instance=grupo)
        if form.is_valid():
            form.save()
            messages.success(request, 'Grupo actualizado correctamente.')
            return redirect('listarGrupos')
    else:
        form = GrupoForm(instance=grupo)
    return render(request, 'catalogos/editarGrupos.html', {'form': form})
    
@login_required
def eliminarGrupos(request, pk):
    grupo = get_object_or_404(Grupo, pk=pk)
    if request.method == 'POST':
        try:
            grupo.delete()
            messages.success(request, 'Grupo eliminado correctamente.')
        except ProtectedError:
            messages.error(request, 'No se puede eliminar: hay alumnos inscritos en este grupo.')
        return redirect('listarGrupos')
    return render(request, 'catalogos/eliminarGrupos.html', {'grupo': grupo})