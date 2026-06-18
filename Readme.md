mi_proyecto_automatizacion/
│
├── config/
│   ├── __init__.py
│   └── settings.py          # Rutas de ejecutables, credenciales de prueba, timeouts
│
├── core/
│   ├── __init__.py
│   └── app_manager.py       # Controla el inicio, conexión y cierre de la aplicación
│
├── pages/                   # Aquí va el Page Object Model (una clase por ventana)
│   ├── __init__.py
│   ├── base_page.py         # Métodos comunes (manejo de esperas, capturas de pantalla)
│   ├── main_window.py       # Ventana principal de la app
│   └── login_dialog.py      # Diálogo de inicio de sesión
│
├── utils/
│   ├── __init__.py
│   └── helpers.py           # Funciones de soporte (manejo de archivos, formateo de datos)
│
├── logs/                    # Carpeta donde se guardarán los archivos de registro
│
├── main.py                  # Script de ejecución principal
├── requirements.txt         # Dependencias del proyecto (pywinauto, etc.)
└── README.md


