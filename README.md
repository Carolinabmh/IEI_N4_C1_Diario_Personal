# Diario Personal

Proyecto desarrollado para las Evaluaciones 1, 2, 3 y 4 de Programación Backend de Ingeniería en Informática, INACAP, utilizando Python, Django y Django REST Framework.

## Descripción

Diario Personal es una aplicación web desarrollada en Django que tiene como propósito digitalizar y centralizar la gestión de entradas personales.

En la primera etapa se implementó la estructura inicial del proyecto, una página de bienvenida, rutas propias de la aplicación y una página de error 404 personalizada.

En la segunda etapa se incorporó una base de datos MySQL y se desarrolló una API REST utilizando Django REST Framework.

En la tercera etapa se implementaron operaciones CRUD mediante vistas basadas en clases (CBV), formularios personalizados, plantillas HTML y un menú de navegación que permite gestionar las entidades directamente desde la aplicación web.

En la cuarta etapa se incorporó autenticación nativa de Django, control de sesiones, autorización mediante grupos y permisos, protección de recursos y documentación OpenAPI mediante Swagger y ReDoc.

## Tecnologías utilizadas

- Python
- Django
- Django REST Framework
- MySQL
- phpMyAdmin
- python-decouple
- drf-yasg
- HTML5
- CSS3
- Bootstrap 5
- JavaScript
- Git y GitHub

Las dependencias del proyecto se encuentran registradas en `requirements.txt`.

## Estructura del proyecto

El proyecto contiene las siguientes aplicaciones:

- **core:** configuración principal de Django.
- **entradas:** gestión de categorías, estados, entradas del diario e historial de cambios de estado.
- **usuarios:** gestión del modelo personalizado de usuarios, registro e inicio de sesión.
- **biblio_app:** aplicación de ejemplo incluida en el proyecto original del docente.

Los archivos principales utilizados son:

- `models.py`: definición de los modelos.
- `views.py`: vistas de la aplicación y ViewSets.
- `forms.py`: formularios personalizados.
- `serializer.py`: serialización de los modelos.
- `urls.py`: configuración de rutas.
- `templates/`: plantillas HTML.
- `static/`: archivos CSS, JavaScript e imágenes.
- `scripts_sql/database.sql`: creación de la base de datos, usuario y permisos.
- `requirements.txt`: dependencias del proyecto.
- `.env`: variables de entorno para la configuración local (no se publica).
- `.env.example`: plantilla de configuración sin credenciales reales.
- `.gitignore`: exclusión de archivos locales y sensibles.

## Modelo de datos

La aplicación utiliza los siguientes modelos:

- **Categoria:** clasifica las entradas del diario.
- **Estado:** identifica el estado de una entrada.
- **Entrada:** almacena el título, contenido y demás información de cada registro personal.
- **HistorialEstado:** permite registrar y consultar los cambios de estado de las entradas.
- **MiUsuario:** modelo personalizado basado en `AbstractUser`, con campos adicionales como teléfono, fecha de nacimiento y biografía.

Las relaciones entre los modelos se gestionan mediante el ORM de Django.

## Instalación y configuración

### 1. Clonar el repositorio

```powershell
git clone -b dev-diario https://github.com/Carolinabmh/IEI_N4_C1_Diario_Personal.git
cd IEI_N4_C1_Diario_Personal
```

### 2. Crear y activar el entorno virtual

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Instalar las dependencias

```powershell
pip install -r requirements.txt
```

### 4. Configurar la base de datos

Iniciar el servicio MySQL mediante WampServer y acceder a phpMyAdmin.

El archivo `scripts_sql/database.sql`, ubicado en la carpeta `scripts_sql/`, contiene las instrucciones necesarias para:

- Crear la base de datos `diario_personal_v2`.
- Crear el usuario `diario_app`.
- Otorgar permisos sobre la base de datos.

Antes de ejecutar el script, reemplazar la contraseña de ejemplo por una contraseña propia.

### 5. Configurar las variables de entorno

Copiar la plantilla `.env.example` en la raíz del proyecto:

```powershell
Copy-Item .env.example .env
```

Realizar esta copia únicamente en una instalación nueva, sin sobrescribir un archivo `.env` existente.

```dotenv
SECRET_KEY=REEMPLAZAR_CON_CLAVE_SECRETA
DEBUG=True
DB_NAME=diario_personal_v2
DB_HOST=localhost
DB_PORT=3306
DB_USER=diario_app
DB_PASSWORD=REEMPLAZAR_CON_CONTRASENA
```

Generar una clave secreta propia mediante:

```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Reemplazar los marcadores por los valores del entorno local. La contraseña debe coincidir con la configurada para el usuario MySQL en el script SQL. Si el usuario MySQL ya existe, utilizar sus credenciales vigentes.

`DEBUG=True` se utiliza para desarrollo local; fuera de ese entorno debe mantenerse desactivado. Las credenciales se leen mediante `python-decouple`. El archivo `.env` real está excluido del repositorio mediante `.gitignore`.

### 6. Aplicar las migraciones

```powershell
python manage.py migrate
```

### 7. Crear un superusuario

```powershell
python manage.py createsuperuser
```

### 8. Verificar la configuración

```powershell
python manage.py check
```

### 9. Iniciar el servidor

```powershell
python manage.py runserver
```

La aplicación estará disponible en:

http://127.0.0.1:8000/

El panel de administración de Django estará disponible en:

http://127.0.0.1:8000/admin/

## API REST

La API REST fue implementada mediante serializers, ViewSets y DefaultRouter de Django REST Framework.

Los endpoints principales de entradas son:

- `GET /api/entradas/`
- `GET /api/entradas/{id}/`
- `POST /api/entradas/`
- `PUT /api/entradas/{id}/`
- `PATCH /api/entradas/{id}/`
- `DELETE /api/entradas/{id}/`

También se encuentran disponibles las siguientes rutas:

- `/api/categorias/`
- `/api/estados/`
- `/api/historial-estados/`
- `/api/usuarios/`

Las rutas permiten gestionar los recursos mediante los métodos HTTP habilitados en sus respectivos ViewSets.

La API de usuarios permite la consulta de información por parte del administrador.

La raíz de la API se encuentra en:

http://127.0.0.1:8000/api/

## CRUD mediante vistas basadas en clases (CBV)

En la Evaluación 3 se implementaron las operaciones de creación, consulta, actualización y eliminación de registros mediante las vistas genéricas de Django.

Las vistas utilizadas son:

- **ListView:** muestra el listado de registros.
- **DetailView:** muestra la información detallada de un registro.
- **CreateView:** permite crear nuevos registros.
- **UpdateView:** permite modificar registros existentes.
- **DeleteView:** permite eliminar registros mediante una confirmación previa.

Estas vistas fueron implementadas para las cinco entidades principales del proyecto.

### Entradas

| Operación | Ruta |
|---|---|
| Listar | `/entradas/` |
| Crear | `/entradas/crear/` |
| Detalle | `/entradas/{id}/` |
| Editar | `/entradas/{id}/editar/` |
| Eliminar | `/entradas/{id}/eliminar/` |

### Categorías

| Operación | Ruta |
|---|---|
| Listar | `/categorias/` |
| Crear | `/categorias/crear/` |
| Detalle | `/categorias/{id}/` |
| Editar | `/categorias/{id}/editar/` |
| Eliminar | `/categorias/{id}/eliminar/` |

### Estados

| Operación | Ruta |
|---|---|
| Listar | `/estados/` |
| Crear | `/estados/crear/` |
| Detalle | `/estados/{id}/` |
| Editar | `/estados/{id}/editar/` |
| Eliminar | `/estados/{id}/eliminar/` |

### Historial de estados

| Operación | Ruta |
|---|---|
| Listar | `/historial/` |
| Crear | `/historial/crear/` |
| Detalle | `/historial/{id}/` |
| Editar | `/historial/{id}/editar/` |
| Eliminar | `/historial/{id}/eliminar/` |

### Usuarios

| Operación | Ruta |
|---|---|
| Listar | `/usuarios/` |
| Crear | `/usuarios/crear/` |
| Detalle | `/usuarios/{id}/` |
| Editar | `/usuarios/{id}/editar/` |
| Eliminar | `/usuarios/{id}/eliminar/` |

## Formularios personalizados

Los formularios se encuentran definidos en los archivos `forms.py` de las aplicaciones correspondientes.

Se utilizaron formularios de Django basados en los modelos, definiendo los campos que se presentan al usuario.

También se incorporaron widgets personalizados y atributos HTML como:

- Clases de Bootstrap.
- Placeholder.
- Campos de texto.
- Áreas de texto.
- Listas desplegables.
- Casillas de verificación.
- Campos de fecha.
- Campos de contraseña.

Los formularios se mantienen separados de las vistas para facilitar la organización y el mantenimiento del código.

## Interfaz y navegación

La interfaz web fue desarrollada utilizando plantillas HTML, Bootstrap y una hoja de estilos CSS personalizada.

Se implementó una plantilla base denominada `base.html`, que permite reutilizar el menú de navegación y los estilos en las diferentes páginas de la aplicación.

La aplicación cuenta con:

- Página de bienvenida pública.
- Menú de navegación adaptable.
- Listados de registros.
- Vistas de detalle.
- Formularios de creación y edición.
- Confirmaciones de eliminación.
- Botones para navegar entre las diferentes vistas.
- Página de error 404 personalizada.

## Gestión de usuarios

Como funcionalidad complementaria se incorporaron las siguientes opciones:

- Registro de usuarios.
- Inicio de sesión.
- Cierre de sesión.
- Diferenciación entre usuarios normales y administradores.

Cada usuario normal puede consultar y gestionar sus propias entradas personales.

El administrador puede acceder a la gestión general de usuarios, categorías, estados y entradas.

## Autenticación y seguridad — Evaluación 4

Se utiliza el sistema de autenticación nativo de Django con el modelo personalizado `MiUsuario`.

### Inicio y cierre de sesión

- Inicio de sesión: `/login/`.
- Registro: `/registro/`.
- Después del inicio de sesión se redirige al listado de entradas.
- Después del cierre de sesión se redirige a la página de bienvenida.
- Las sesiones se almacenan en la base de datos y se configuran con una duración de 3600 segundos y expiración al cerrar el navegador.

### Autorización y protección de recursos

- `LoginRequiredMixin`: exige autenticación para acceder a las vistas protegidas.
- `PermissionRequiredMixin`: comprueba los permisos necesarios para las operaciones protegidas.
- Los permisos de Django distinguen consulta (`view`), creación (`add`), modificación (`change`) y eliminación (`delete`).
- Se restringe el acceso a las entradas personales según el usuario autenticado.
- La API REST aplica controles de acceso mediante las clases de permisos de Django REST Framework.

### Grupos y permisos

Los grupos y permisos se administran desde `/admin/`. En una instalación nueva, el administrador debe configurar los grupos y asignar los permisos correspondientes a cada perfil, ya que las migraciones crean los permisos de los modelos, pero no reproducen por sí solas los grupos configurados durante el desarrollo.

1. Ingresar al panel de administración con un superusuario.
2. Crear un grupo y asignar los permisos de los modelos según las operaciones autorizadas.
3. Crear o seleccionar un usuario normal y asignarlo al grupo.
4. Iniciar sesión con ese usuario y comprobar tanto las operaciones permitidas como las restringidas.

### Protección de credenciales y solicitudes

- Uso de variables de entorno para la clave secreta y las credenciales MySQL.
- Protección CSRF mediante el middleware de Django.
- Uso del ORM para las operaciones de persistencia.
- Escape de contenido en las plantillas HTML de Django.

## Documentación OpenAPI

La documentación de la API REST se genera mediante `drf-yasg`, configurado en `core/urls.py`.

| Documentación | URL local |
|---|---|
| Swagger UI | http://127.0.0.1:8000/swagger/ |
| ReDoc | http://127.0.0.1:8000/redoc/ |

Swagger permite consultar y probar las operaciones disponibles de la API. ReDoc permite consultar la documentación de endpoints, parámetros, esquemas y respuestas.

Ambas interfaces requieren autenticación. El esquema se configura con `public=False`, por lo que la documentación puede variar según los permisos del usuario autenticado.

## Persistencia de datos

La información se almacena en MySQL mediante el ORM de Django.

Las tablas y registros pueden consultarse desde phpMyAdmin.

La estructura de la base de datos se administra mediante las migraciones de Django.

## Pruebas realizadas

Durante el desarrollo se realizaron pruebas de:

- Creación de registros.
- Listado y consulta de registros.
- Actualización de registros.
- Eliminación de registros.
- Navegación entre las páginas.
- Visualización de la página de bienvenida.
- Registro e inicio de sesión de usuarios.
- Cierre de sesión.
- Visualización de entradas según el usuario autenticado.
- Consulta de los endpoints de la API REST.
- Persistencia de información en MySQL.
- Acceso a Swagger y ReDoc con un usuario autenticado.
- Rechazo de una solicitud POST sin token CSRF (HTTP 403).
- Almacenamiento de una cadena de prueba de inyección SQL como texto, sin ejecución en el caso probado.
- Visualización de una etiqueta de prueba XSS como texto, sin ejecución del script en el caso probado.

Estas pruebas de seguridad corresponden a casos específicos y no constituyen una auditoría integral.

Las pruebas se realizaron mediante el navegador web, la interfaz de Django REST Framework y la revisión de las solicitudes HTTP en la terminal del servidor.

## Control de versiones

El código fuente se encuentra alojado en GitHub:

https://github.com/Carolinabmh/IEI_N4_C1_Diario_Personal

La rama de desarrollo utilizada es `dev-diario`.

## Estado del proyecto

### Evaluación 1

- Estructura inicial del proyecto.
- Página de bienvenida.
- Configuración de rutas.
- Página de error 404 personalizada.

### Evaluación 2

- Modelos y relaciones.
- Migraciones.
- Conexión con MySQL.
- Serializers y ViewSets.
- API REST.
- Variables de entorno.
- Script SQL.

### Evaluación 3

- CRUD de las cinco entidades principales.
- Implementación de 25 vistas basadas en clases.
- Formularios personalizados.
- Widgets y atributos HTML.
- Plantillas HTML.
- Bootstrap y CSS personalizado.
- Menú de navegación.
- Gestión de usuarios.
- Pruebas de funcionamiento.

### Evaluación 4

- Autenticación nativa de Django.
- Inicio y cierre de sesión y configuración de sesiones.
- Protección de vistas mediante mixins de autenticación y permisos.
- Administración de grupos y permisos.
- Protección de credenciales mediante variables de entorno.
- Plantilla `.env.example` y organización del script SQL.
- Documentación OpenAPI mediante Swagger y ReDoc.
- Pruebas de autenticación y seguridad.

El proyecto integra las cuatro etapas de las evaluaciones de Programación Backend.

## Información académica

- **Nombre:** Carolina Maldonado.
- **Carrera:** Ingeniería en Informática.
- **Sección:** IEI_N4_C1
- **Asignatura:** Programación Backend.
- **Proyecto:** Diario Personal.
