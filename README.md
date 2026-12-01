# Sistema Escolar con Django

Aplicación web académica desarrollada con Django. La configuración actual utiliza SQLite. Desde Catálogos se administran carreras, planes, materias y grupos; cada materia puede asignarse a varios grupos y cada grupo puede incluir varias materias.

## Alcance actual

| Módulo | Ruta | Estado de la versión revisada |
| --- | --- | --- |
| Inicio | `/` | Pantalla principal y menú de navegación. |
| Catálogos | `/catalogos/` | Administración de carreras, planes, materias y grupos. Desde Materias se pueden asignar una o varias materias a grupos. |
| Inscripción | `/inscripcion/` | Menú con opciones para registrar, consultar, modificar y cancelar una inscripción. Los flujos están pendientes de implementación. |
| Tutorías | `/tutorias/` | Pantalla informativa del módulo. La gestión de tutorías está pendiente de implementación. |
| Usuarios | `/usuarios/` | Formulario visual con correo, nombre y teléfono. El guardado de usuarios desde este formulario está pendiente. |
| Alumnos | Sin ruta propia | App incluida en la configuración del proyecto, pendiente de modelos y pantallas. |
| Administración de Django | `/admin/` | Panel para administrar carreras y planes de estudio con una cuenta autorizada. |

## Instalación local

El entorno local verificado usa **Python 3.14.4**, **Django 6.1.2** y SQLite. Si ya tienes una copia del proyecto, entra en la carpeta donde está `manage.py` y crea el entorno virtual. Para obtener una copia desde GitHub, usa Git.

```bash
git clone https://github.com/Michellee234/DjangoEscuela.git
cd DjangoEscuela/sistema_escolar
```

En macOS o Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

En Windows con PowerShell:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instala las dependencias con el entorno activo:

```bash
python -m pip install "Django==6.1.2"
```

SQLite queda configurado en `sistema_escolar/settings.py`; no es necesario instalar ni iniciar un servidor de base de datos. El archivo local es `sistema_escolar/db.sqlite3`.

### Aplicar migraciones y ejecutar el sistema

```bash
python manage.py migrate
python manage.py check
python manage.py runserver
```

Abre [http://127.0.0.1:8000/](http://127.0.0.1:8000/). `migrate` crea y actualiza las tablas en SQLite, incluida la tabla intermedia que permite asociar materias y grupos. Ejecuta este comando después de descargar cambios que incluyan nuevas migraciones.

Para ingresar al panel administrativo, crea una cuenta local con `python manage.py createsuperuser` desde otra terminal con el entorno activo y abre [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/).

## Registrar y consultar una carrera

1. En el menú lateral, selecciona **Catálogos** y después **Carreras**.
2. Haz clic en **Nueva Carrera**.
3. Captura la clave, el nombre y la duración. Para una demostración puedes usar `TIC01`, `Ingeniería en TIC` y `9` con una clave que todavía no exista en tu base.
4. Presiona **Guardar**. La aplicación regresa al catálogo y muestra el nuevo registro en la tabla.

La clave admite hasta 10 caracteres y debe ser única. Si intentas registrarla por segunda vez, el formulario muestra un error y conserva el registro original. Desde el listado también puedes editar o eliminar una carrera.

## Asignar materias a grupos

1. En el menú lateral, abre **Catálogos** y selecciona **Materias**.
2. En la materia que deseas asignar, haz clic en **Asignar a grupos**.
3. Selecciona uno o varios grupos y guarda los cambios.
4. En **Grupos**, la columna **Materias** muestra las materias asignadas.

La relación es de muchos a muchos: una materia puede ofrecerse en varios grupos y un grupo puede tener varias materias. La selección se guarda mediante la tabla intermedia `catalogos_materia_grupos`.

## Estructura técnica

| Ubicación dentro de `sistema_escolar/` | Responsabilidad |
| --- | --- |
| `manage.py` | Comandos locales de Django, como migrar la base e iniciar el servidor. |
| `sistema_escolar/settings.py` y `sistema_escolar/urls.py` | Configuración de Django y distribución de rutas por app. |
| `catalogos/` | Modelos `Carrera`, `Plan`, `Materia` y `Grupo`; formularios, vistas, rutas y migraciones, incluida la asignación de materias a grupos. |
| `inicio/`, `inscripcion/`, `tutorias/`, `usuarios/` y `alumnos/` | Apps del portal escolar en distintos estados de implementación. |
| `templates/base.html` | Plantilla común de Django que integra la estructura de SB Admin. |
| `static/` | Recursos CSS y JavaScript de SB Admin, incluido Bootstrap 5.2.3. |

Django dirige cada solicitud a una vista según la URL. En los catálogos, las vistas consultan y guardan los registros mediante el ORM y renderizan las plantillas de cada módulo.

### Plantilla y diseño de la interfaz

La interfaz del portal se diseñó a partir de **SB Admin 7.0.7**, una plantilla de panel administrativo de Start Bootstrap. Se adaptaron la barra superior, el menú lateral y el área de contenido para incorporar la navegación y las pantallas del Sistema Escolar. Los módulos que utilizan `base.html` comparten esta estructura y muestran su contenido mediante los bloques de plantillas de Django. Los estilos y scripts se cargan desde `static/` con la etiqueta `{% static %}`.

Crédito de la plantilla a [Start Bootstrap](https://startbootstrap.com/template/sb-admin), con [licencia MIT](https://github.com/StartBootstrap/startbootstrap-sb-admin/blob/v7.0.7/LICENSE).

### Modelo de datos

| Modelo | Tabla | Campos principales |
| --- | --- | --- |
| `Carrera` | `catalogos_carrera` | `id` (clave primaria), `clave` (texto, máximo 10, única), `nombre` (texto, máximo 50), `duracion` (entero, valor predeterminado 10). |
| `Plan` | `catalogos_plan` | `id` (clave primaria), `clave` (texto, máximo 20), `nombre` (texto, máximo 50), `carrera_id` (clave foránea obligatoria). |
| `Materia` | `catalogos_materia` | `id`, `claveMateria`, `nombre`, `plan_id` y relación muchos a muchos con `Grupo`. |
| `Grupo` | `catalogos_grupo` | `id`, `clave`, `nombre`, `carrera_id` y relación muchos a muchos con `Materia`. |

Una carrera puede tener cero o varios planes y grupos. Cada plan pertenece a una carrera y cada materia a un plan. La relación entre materias y grupos es muchos a muchos y permite asignar materias desde el catálogo.

## Pruebas y pendientes

La configuración de Django se comprobó con `python manage.py check`, y las migraciones locales se aplicaron con `python manage.py migrate`, incluida `catalogos.0006_materia_grupos`.

| Comprobación | Resultado observado |
| --- | --- |
| Comprobación | Resultado |
| --- | --- |
| Configuración de Django | `python manage.py check` terminó sin errores. |
| Migración de la relación Materia–Grupo | `catalogos.0006_materia_grupos` se aplicó correctamente en la base local. |
| Pruebas automatizadas | Aún no hay pruebas automatizadas definidas para la asignación de materias a grupos. |

El estado funcional de los demás módulos no se volvió a verificar en esta actualización.
