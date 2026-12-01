from django.urls import include, path

from . import views
from sistema_escolar.crud import rutas_crud

urlpatterns = [
    path('', views.inicio, name='catalogos'),
    path('listarCarreras/', views.listarCarreras, name='listarCarreras'),
    path('crearCarreras/', views.crearCarreras, name='crearCarreras'),
    path('editarCarreras/<int:pk>/', views.editarCarreras, name='editarCarreras'),
    path('eliminarCarrera/<int:pk>/', views.eliminarCarreras, name='eliminarCarrea'),
    path('planes/', include(rutas_crud('planes', views.planes))),
]