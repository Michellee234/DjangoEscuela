from django.urls import include, path

from . import views
from sistema_escolar.crud import rutas_crud

urlpatterns = [
    path('', views.inicio, name='catalogos'),
    path('listarCarreras/', views.listarCarreras, name='listarCarreras'),
    path('crearCarreras/', views.crearCarreras, name='crearCarreras'),
    path('editarCarreras/<int:pk>/', views.editarCarreras, name='editarCarreras'),
    path('eliminarCarrera/<int:pk>/', views.eliminarCarreras, name='eliminarCarrera'),
    path('planes/', include(rutas_crud('planes', views.planes))),
    path('listarMaterias/', views.listarMaterias, name='listarMaterias'),
    path('agregarMaterias/', views.agregarMaterias, name='agregarMaterias'),
    path('editarMaterias/<int:pk>/', views.editarMaterias, name='editarMaterias'),
    path('eliminarMaterias/<int:pk>/', views.eliminarMaterias, name='eliminarMaterias'),
    path('asignarMaterias/<int:pk>/', views.asignarMaterias, name='asignarMaterias'),
    path('listarGrupos/', views.grupos, name='listarGrupos'),
    path('agregarGrupos/', views.agregarGrupos, name='agregarGrupos'),
    path('editarGrupos/<int:pk>/', views.editarGrupos, name='editarGrupos'),
    path('eliminarGrupos/<int:pk>/', views.eliminarGrupos, name='eliminarGrupos'),
]