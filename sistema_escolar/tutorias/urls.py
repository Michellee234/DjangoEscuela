from sistema_escolar.crud import rutas_crud

from .views import tutorias

urlpatterns = rutas_crud('tutorias', tutorias)