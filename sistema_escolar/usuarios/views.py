from django.shortcuts import render

from sistema_escolar.crud import vistas_crud

from .models import Usuario

usuarios = vistas_crud(
    Usuario, 'usuarios', 'Usuarios',
    (('nombre', 'Nombre'), ('correo', 'Correo'), ('telefono', 'Teléfono'),
     ('rol', 'Rol'), ('activo', 'Activo')),
    campos=('nombre', 'correo', 'telefono', 'rol', 'activo'),
)
