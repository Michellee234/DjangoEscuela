"""CRUD genérico reutilizable por todos los módulos.

Uso:
    # views.py
    alumnos = vistas_crud(Alumno, 'alumnos', 'Alumnos', columnas, campos=(...))
    # urls.py
    urlpatterns = rutas_crud('alumnos', alumnos)
"""
from types import SimpleNamespace

from django import forms
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import CharField, ProtectedError, Q, TextField
from django.shortcuts import redirect
from django.urls import path, reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView


def _valor(obj, campo):
    """Valor legible de un campo para mostrarlo en la tabla."""
    if obj._meta.get_field(campo).choices:
        return getattr(obj, f'get_{campo}_display')()
    valor = getattr(obj, campo)
    if valor is None or valor == '':
        return '—'
    if isinstance(valor, bool):
        return 'Sí' if valor else 'No'
    return valor


def _estilo(campo):
    """Aplica clases de Bootstrap a cada campo del formulario."""
    widget = campo.widget
    if isinstance(widget, forms.CheckboxInput):
        clase = 'form-check-input'
    elif isinstance(widget, (forms.Select, forms.SelectMultiple)):
        clase = 'form-select'
    else:
        clase = 'form-control'
    if isinstance(campo, forms.DateField) and not isinstance(campo, forms.DateTimeField):
        campo.widget = widget = forms.DateInput(format='%Y-%m-%d', attrs={'type': 'date'})
    if isinstance(widget, forms.Textarea):
        widget.attrs.setdefault('rows', 3)
    widget.attrs['class'] = clase


def vistas_crud(modelo, prefijo, titulo, columnas, campos, descripcion='', buscar=None):
    """Crea las 4 vistas (listar, crear, editar, eliminar) de un modelo.

    columnas: tuplas (campo, etiqueta) que se muestran en la tabla.
    campos:   campos que aparecen en el formulario.
    buscar:   lookups para el buscador; por defecto, las columnas de texto.
    """
    nombres = [c for c, _ in columnas]
    relaciones = [c for c in nombres if modelo._meta.get_field(c).is_relation]
    if buscar is None:
        buscar = [c for c in nombres
                  if isinstance(modelo._meta.get_field(c), (CharField, TextField))]
    url_lista = reverse_lazy(prefijo)

    class Formulario(forms.ModelForm):
        class Meta:
            model = modelo
            fields = campos

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            for campo in self.fields.values():
                _estilo(campo)

    class Base(LoginRequiredMixin):
        model = modelo
        accion = ''

        def get_context_data(self, **kwargs):
            contexto = super().get_context_data(**kwargs)
            contexto.update(
                titulo=titulo, descripcion=descripcion, accion=self.accion,
                url_lista=prefijo, url_crear=f'{prefijo}_crear',
                url_editar=f'{prefijo}_editar', url_eliminar=f'{prefijo}_eliminar',
            )
            return contexto

    class Listar(Base, ListView):
        template_name = 'crud/lista.html'
        paginate_by = 10

        def get_queryset(self):
            qs = modelo.objects.all().order_by('pk')
            if relaciones:
                qs = qs.select_related(*relaciones)
            q = self.request.GET.get('q', '').strip()
            if q and buscar:
                filtro = Q()
                for lookup in buscar:
                    filtro |= Q(**{f'{lookup}__icontains': q})
                qs = qs.filter(filtro)
            return qs

        def get_context_data(self, **kwargs):
            contexto = super().get_context_data(**kwargs)
            contexto['encabezados'] = [etiqueta for _, etiqueta in columnas]
            contexto['filas'] = [
                {'pk': o.pk, 'valores': [_valor(o, c) for c in nombres]}
                for o in contexto['object_list']
            ]
            contexto['q'] = self.request.GET.get('q', '').strip()
            contexto['hay_busqueda'] = bool(buscar)
            return contexto

    class Crear(Base, SuccessMessageMixin, CreateView):
        form_class = Formulario
        template_name = 'crud/form.html'
        success_url = url_lista
        success_message = 'Registro creado correctamente.'
        accion = 'Nuevo registro'

    class Editar(Base, SuccessMessageMixin, UpdateView):
        form_class = Formulario
        template_name = 'crud/form.html'
        success_url = url_lista
        success_message = 'Registro actualizado correctamente.'
        accion = 'Editar registro'

    class Eliminar(Base, DeleteView):
        template_name = 'crud/eliminar.html'
        success_url = url_lista
        accion = 'Eliminar registro'

        def form_valid(self, form):
            try:
                respuesta = super().form_valid(form)
            except ProtectedError:
                messages.error(
                    self.request,
                    'No se puede eliminar: el registro está siendo usado por otros datos.')
                return redirect(prefijo)
            messages.success(self.request, 'Registro eliminado correctamente.')
            return respuesta

    return SimpleNamespace(listar=Listar, crear=Crear, editar=Editar, eliminar=Eliminar)


def rutas_crud(prefijo, vistas):
    """URLs del CRUD. El listado se llama igual que el prefijo."""
    return [
        path('', vistas.listar.as_view(), name=prefijo),
        path('crear/', vistas.crear.as_view(), name=f'{prefijo}_crear'),
        path('<int:pk>/editar/', vistas.editar.as_view(), name=f'{prefijo}_editar'),
        path('<int:pk>/eliminar/', vistas.eliminar.as_view(), name=f'{prefijo}_eliminar'),
    ]