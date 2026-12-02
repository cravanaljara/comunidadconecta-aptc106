# ComunidadConecta — Semana 8 (APTC106)

Proyecto académico de Taller de Desarrollo Web y Móvil, Universidad Andrés Bello. Incluye un **prototipo móvil PWA distribuible** y el **CRUD Django de la Semana 6** como antecedente. **No representa un sistema municipal real.**

## Estado real del proyecto
- `web-movil/`: demo de reportes que funciona en un navegador mediante HTML, CSS y JavaScript, con crear, listar, editar, eliminar y guardar en `localStorage`. Tiene `manifest.webmanifest` y `sw.js` para instalación y caché sin conexión cuando el navegador es compatible.
- `backend_s6/`: código Django desarrollado en la Semana 6, con modelo `Reporte` y CRUD web; requiere instalar dependencias y probarlo por separado.
- **No hay sincronización PWA ↔ Django ni despliegue cloud de Django.** Los reportes de la PWA no son compartidos entre dispositivos. No se deben ingresar datos personales reales.

## Requisitos mínimos
- Python 3 para levantar un servidor HTTP de prueba (o Visual Studio Code con Live Server).
- Navegador moderno en computador o Android. En celular, para instalar se necesita normalmente servir la PWA desde una URL HTTPS, como GitHub Pages.
- Para el CRUD Django: Python compatible con Django 5.2 y conexión para instalar paquetes.

## 1. Ejecutar la versión móvil en un computador externo
1. Descargar el ZIP o clonar el repositorio público y extraerlo.
2. Abrir PowerShell en la carpeta raíz del proyecto.
3. Ejecutar:
   ```powershell
   cd web-movil
   py -m http.server 8000
   ```
4. Abrir `http://localhost:8000` en Chrome o Edge.
5. Elegir **Nuevo reporte**, completar los campos obligatorios y guardar. Volver a **Mis reportes**, editar o eliminar. Actualizar la página para comprobar que los datos persisten en ese navegador.
6. Abrir las herramientas del navegador y, después de cargar la web una vez, comprobar opcionalmente el modo sin conexión. No se promete compatibilidad offline en cualquier navegador.

> No abrir `index.html` con doble clic para comprobar el service worker: se necesita `localhost` o HTTPS.

## 2. Publicar en GitHub y distribuir sin tienda
1. Iniciar sesión en GitHub y crear un **repositorio público** llamado, por ejemplo, `comunidadconecta-aptc106`.
2. Subir los archivos de este ZIP a la rama `main`, incluido este `README.md`, y registrar el primer commit. **No subir contraseñas ni bases de datos locales.**
3. Entrar en **Settings → Pages**, elegir **Deploy from a branch**, rama `main` y carpeta `/docs` si se preparó, o publicar el contenido de `web-movil` como raíz del repositorio de Pages. Para simplificar, esta carpeta puede copiarse a `/docs` en la raíz del repositorio y seleccionarse `/docs`.
4. Esperar a que GitHub Pages publique una URL HTTPS. Abrir ese enlace desde un celular compatible.
5. En Chrome para Android, usar el menú del navegador y **Instalar aplicación** o **Añadir a pantalla principal** si aparece. Verificar el acceso desde el icono, la creación y edición de un reporte y la persistencia al reiniciar.
6. Guardar capturas reales: repositorio público, `README`, URL HTTPS, pantalla del móvil y pruebas de operaciones. Incluir URL en el informe solo cuando exista.

**Importante:** este ZIP está listo para subirse, pero el repositorio y el enlace HTTPS deben crearse desde una cuenta de GitHub; no se han creado ni verificado aquí.

## 3. Alternativa de distribución Android: Capacitor (solo propuesta)
Otra posibilidad es empaquetar `web-movil` en una app Android usando Capacitor y Android Studio. Se requiere Node.js, Android Studio/SDK, crear el proyecto Capacitor, configurar `webDir`, añadir Android, sincronizar archivos y generar un APK para instalación directa. El proyecto **no incluye un APK compilado**, una firma de publicación ni pruebas Android.
Documentación: https://capacitorjs.com/docs/getting-started y https://capacitorjs.com/docs/android

## 4. Ejecutar el CRUD Django de Semana 6
Desde la raíz del repositorio:
```powershell
cd backend_s6
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py test apps.movies -v 2
python manage.py runserver
```
Abrir `http://127.0.0.1:8000/`. Es una aplicación independiente que no comparte datos con la PWA.

## 5. Estructura
```text
README.md                 Guía principal para otro equipo
.gitignore                Excluye datos privados y entorno virtual
web-movil/
  index.html              Vistas web/móvil
  app.js                  CRUD local y validaciones
  style.css               Diseño responsivo
  manifest.webmanifest    Datos de instalación PWA
  sw.js                   Caché de archivos
  icons/                  Íconos 192 y 512 píxeles
backend_s6/               CRUD Django de la Semana 6
```

## 6. Pruebas manuales sugeridas
| ID | Acción | Resultado esperado |
|---|---|---|
| P01 | Crear reporte válido | Aparece en el listado |
| P02 | Crear sin título | Navegador impide enviar |
| P03 | Editar reporte | Se conserva el cambio |
| P04 | Eliminar y confirmar | Desaparece del listado |
| P05 | Recargar | Datos persisten en el mismo navegador |
| P06 | Instalar por HTTPS | Abre desde icono en equipo compatible |
| P07 | Probar sin conexión tras carga | Recursos estáticos disponibles según soporte |

Las pruebas P06 y P07 se deben registrar con capturas reales desde el dispositivo utilizado.

## Referencias
- Vargas, M. (2022). *Funcionamiento básico para levantar un servicio web en cloud*. Universidad Andrés Bello.
- Vargas, M. (2022). *Tutorial para despliegue de aplicativo web*. Universidad Andrés Bello.
- MDN. *Making PWAs installable*. https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable
- Capacitor. *Android documentation*. https://capacitorjs.com/docs/android
- GitHub Docs. *Creating a GitHub Pages site*. https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site
