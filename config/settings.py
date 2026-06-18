from pathlib import Path
from dotenv import load_dotenv
import os

# Ruta base del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

# Cargar .env
load_dotenv(BASE_DIR / ".env")

# Datasul
DATASUL_BAT = os.getenv("RUTA_DATASUL_BAT")
DATASUL_TITLE = "Datasul"

# Credenciales
DATASUL_USER = os.getenv("USUARIO_DATASUL")
DATASUL_PASSWORD = os.getenv("PASSWORD_DATASUL")
TRANSACCION_NUM_REPORTE_PRODUCCION = os.getenv("TRANSACCION_NUM_REPORTE_PRODUCCION")

# Tiempo máximo de espera
TIMEOUT = 90