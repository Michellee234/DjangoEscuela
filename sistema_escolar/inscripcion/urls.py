from sistema_escolar.crud import rutas_crud

from .views import inscripciones

urlpatterns = rutas_crud('inscripcion', inscripciones)