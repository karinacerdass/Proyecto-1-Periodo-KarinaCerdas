====================================================
 PULSE CONTACTS — README
====================================================

REQUISITOS:
  Python 3.8+
  pip install flask openpyxl

ESTRUCTURA:
  app.py                  → Servidor Flask principal
  contactos.xlsx          → Base de datos (se crea automáticamente)
  templates/              → Plantillas HTML
    index.html            → Login
    base.html             → Plantilla base (sidebar)
    principal.html        → Dashboard / Inicio
    agregar.html          → Formulario agregar contacto
    buscar.html           → Buscar contactos
    contactos.html        → Lista de todos los contactos
    detalle.html          → Más información de un contacto
    editar.html           → Formulario editar contacto
    reportes.html         → Reporte general
  static/
    css/                  → Hojas de estilo por página
    js/                   → Scripts por página
    img/                  → logo.png, mascota.png

CÓMO EJECUTAR:
  1. Instalar dependencias:
       pip install flask openpyxl

  2. Ejecutar la aplicación:
       python app.py

  3. Abrir en el navegador:
       http://127.0.0.1:5000

CREDENCIALES DE ACCESO:
  Usuario:    admin
  Contraseña: 1234

NOTAS:
  - El archivo contactos.xlsx se crea automáticamente con 5
    contactos de prueba si no existe.
  - Todas las rutas requieren sesión iniciada.
  - Las imágenes logo.png y mascota.png deben estar en static/img/
====================================================
