# IdentificadorQR: Sistema de Gestión de Credenciales con Códigos QR

## Descripción del Proyecto

IdentificadorQR es una aplicación web diseñada para la gestión segura y eficiente de credenciales de empleados utilizando códigos QR. Permite el registro de empleados, la generación de credenciales con códigos QR únicos y el monitoreo de accesos a través de un escáner de cámara. El sistema cuenta con un panel de administración protegido para la gestión de usuarios y la visualización de la bitácora de accesos, mientras que el lector QR funciona como la interfaz principal para el control de entrada/salida.

## Características

*   **Registro de Empleados:** Añade nuevos empleados con su información personal y fotografía.
*   **Generación de Credenciales QR:** Crea automáticamente un código QR único para cada empleado, el cual puede ser descargado como imagen PNG.
*   **Panel de Administración:** Una interfaz protegida por autenticación para:
    *   Registrar y visualizar empleados.
    *   Descargar credenciales.
    *   Acceder a la bitácora de accesos.
*   **Lector de Códigos QR:** Interfaz principal para escanear credenciales y registrar accesos (permitidos o denegados).
*   **Bitácora de Accesos:** Registra y visualiza todos los intentos de acceso, detallando empleado, departamento de destino, fecha/hora y estatus.
*   **Arquitectura Limpia:** Separación de estilos (CSS) y lógica (JavaScript) en archivos externos.
*   **Interfaz Moderna:** Diseño atractivo y responsive basado en Bootstrap 5, Google Fonts y Bootstrap Icons.

## Tecnologías Utilizadas

*   **Backend:** Flask (Python)
    *   Flask-SQLAlchemy para la gestión de base de datos.
    *   Flask-Login para la autenticación de usuarios.
    *   Werkzeug para seguridad (hashing de contraseñas).
*   **Base de Datos:** SQLite
*   **Frontend:** HTML, CSS, JavaScript
    *   Bootstrap 5.3.0 para el diseño responsive.
    *   Bootstrap Icons para iconografía.
    *   Google Fonts ('Poppins') para tipografía.
    *   HTML5-QRCode para la funcionalidad de escaneo QR.
*   **Generación de QR:** `qrcode` (librería Python)
*   **Manipulación de Imágenes:** `Pillow` (PIL - Python Imaging Library)

## Configuración y Ejecución del Proyecto

Sigue estos pasos para poner en marcha el proyecto en tu entorno local.

### 1. Clonar el Repositorio

```bash
git clone <url_del_repositorio> # Reemplaza con la URL real de tu repositorio
cd IdentificadorQR
```

### 2. Crear y Activar el Entorno Virtual

Es altamente recomendable usar un entorno virtual para gestionar las dependencias del proyecto.

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar Dependencias

```bash
pip install -r requirements.txt
```

### 4. Crear un Usuario Administrador

El sistema requiere un usuario administrador para acceder al panel de gestión y la bitácora. Puedes crearlo usando el siguiente comando:

```bash
export FLASK_APP=run.py
flask create-admin <nombre_de_usuario> <contraseña>
# Ejemplo: flask create-admin admin admin
```
**Nota:** Sustituye `<nombre_de_usuario>` y `<contraseña>` por las credenciales que desees.

### 5. Ejecutar la Aplicación

Una vez configurado, puedes iniciar la aplicación Flask:

```bash
export FLASK_APP=run.py
flask run
```

La aplicación estará disponible en `http://127.0.0.1:5000/`.

## Uso

### Lector QR (Página Principal)

*   Accede a `http://127.0.0.1:5000/` para utilizar el escáner de códigos QR.
*   Este es el punto de entrada principal para el personal de seguridad o control de accesos.

### Panel de Administración

*   Para acceder al panel de administración (registro de empleados, bitácora), dirígete a `http://127.0.0.1:5000/login`.
*   Ingresa las credenciales del usuario administrador que creaste en el paso 4.
*   Una vez dentro, podrás:
    *   Gestionar empleados y generar sus credenciales QR.
    *   Ver la "Bitácora de Accesos" para monitorear todas las entradas y salidas.

## Estructura de Archivos (Simplificada)

```
IdentificadorQR/
├── app/
│   ├── static/
│   │   ├── css/
│   │   │   └── styles.css
│   │   ├── js/
│   │   │   ├── bitacora.js
│   │   │   └── scanner.js
│   │   └── uploads/
│   │       └── ... (fotos de empleados)
│   ├── templates/
│   │   ├── bitacora.html
│   │   ├── index.html
│   │   ├── login.html
│   │   └── scanner.html
│   ├── __init__.py         # Configuración de Flask y SQLAlchemy
│   ├── models.py           # Definición de modelos de base de datos
│   ├── routes.py           # Definición de rutas (API y Web)
│   └── utils.py            # Funciones de utilidad (QR, gafetes)
├── requirements.txt        # Dependencias del proyecto
├── run.py                  # Script para ejecutar la aplicación y comandos CLI
└── credenciales.db         # Base de datos SQLite (generada al iniciar la app)
└── .gitignore              # Archivos y directorios a ignorar por Git
```

## Contribución

¡Las contribuciones son bienvenidas! Si tienes alguna sugerencia o mejora, no dudes en abrir un "issue" o enviar un "pull request".
