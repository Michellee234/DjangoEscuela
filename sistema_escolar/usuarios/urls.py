from sistema_escolar.crud import rutas_crud

from .views import usuarios

urlpatterns = rutas_crud('usuarios', usuarios)