import time
import sys
from main import main  # Importamos tu función principal

# Configura el intervalo de tiempo aquí (en segundos)
# 3600 segundos = 1 hora
# 14400 segundos = 4 horas
# 180 segundos = 3 minutos
INTERVALO_SEGUNDOS = 180 

def ejecutar_ciclo():
    print("\n" + "="*50)
    print(f"🤖 INICIANDO EJECUCIÓN DEL ROBOT: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*50 + "\n")
    
    try:
        # Ejecuta todo tu flujo (Login -> Reporte -> Cierre -> Logout)
        main()
        print("\n" + "="*50)
        print(f"✔ EJECUCIÓN FINALIZADA CON ÉXITO: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    except Exception as e:
        print("\n" + "❌"*25)
        print(f"ERROR CRÍTICO EN LA EJECUCIÓN: {e}")
        print("❌"*25 + "\n")
    
    print(f"Dormiendo por {INTERVALO_SEGUNDOS / 60:.1f} minutos hasta la próxima ejecución...\n")

if __name__ == "__main__":
    print("🚀 Orquestador de RobotDatasul 1.0 Iniciado.")
    
    while True:
        ejecutar_ciclo()
        time.sleep(INTERVALO_SEGUNDOS)