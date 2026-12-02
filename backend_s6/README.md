# ComunidadConecta — Semana 6 (APTC106)

**Adaptación académica del CRUD de películas** entregado en `APTC106_s6_crud2.zip`.
El ejemplo inicial tenía modelos `Movies`/`Categories`, vistas basadas en funciones y operaciones CRUD. Esta adaptación conserva Django, su patrón MVT, el módulo `apps/movies` como antecedente estructural y las vistas basadas en funciones, pero reemplaza el dominio por reportes ciudadanos.

## Requisitos
- Python 3.10–3.13 (usar versión compatible con Django 5.2).
- Python con pip y conexión a Internet **para instalar dependencias en tu computador**.

## Iniciar en Windows (PowerShell)
```powershell
cd ComunidadConecta_S6
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
En Linux/macOS activar con `source .venv/bin/activate` y ejecutar los mismos comandos `python`.
En el navegador abrir `http://127.0.0.1:8000/`; la aplicación redirige al ingreso `/ingresar/`.

## Probar las operaciones
1. Ingresar con el usuario creado.
2. **Crear:** Nuevo reporte → completar título, descripción, dirección y categoría.
3. **Leer:** consultar listado y vista de detalle.
4. **Actualizar:** editar título o descripción, o modificar estado.
5. **Eliminar:** abrir confirmación y enviar formulario POST.
6. Probar validación dejando el título vacío.

## Tests incluidos
```powershell
python manage.py check
python manage.py test apps.movies -v 2
```
La suite está preparada, pero requiere ejecutarse en un computador con Django instalado. No se incluyen capturas ni resultados inventados.

## Seguridad y alcance
Esta es una demo educativa local, no un sistema municipal real. El inicio de sesión usa autenticación integrada de Django. **Todos los usuarios autenticados tienen acceso al CRUD:** falta autorización por roles antes de producción. No se deben ingresar datos personales reales. `SECRET_KEY` de respaldo y `DEBUG=1` son exclusivamente para desarrollo local; en producción deben usarse variables de entorno, `DEBUG=0`, HTTPS y configuración de hosts, además de pruebas y autorización.

## Estructura del proyecto
- `crud/`: configuración y rutas generales.
- `apps/movies/models.py`: modelo `Reporte` (nombre de directorio original conservado como evidencia de adaptación).
- `apps/movies/forms.py`: formularios de creación/edición y estado.
- `apps/movies/views.py`: vistas CRUD basadas en funciones.
- `apps/movies/urls.py`: rutas del CRUD.
- `apps/movies/templates/movies/`: interfaz HTML responsiva.
- `apps/movies/tests.py`: seis pruebas unitarias/integración básicas.

## Relación con Semana 5
Se aplican recomendaciones de seguridad: eliminación confirmada por POST, autenticación en vistas, formularios con validación, pruebas y rutas organizadas. La futura interfaz móvil y API REST quedan fuera del MVP de Semana 6.
