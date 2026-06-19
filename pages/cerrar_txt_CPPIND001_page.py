# pages/cerrar_txt_CPPIND001_page.py
import time
from pywinauto import Desktop

class CerrarTxtCPPIND001Page:
    def __init__(self, window_principal=None):
        self.window_principal = window_principal
        self.ventana_tmp = None

    def esta_abierta(self, timeout=15):
        """
        Verifica si el Bloc de notas con el reporte CPPIND001.tmp está abierto.
        """
        print(f"Verificando si la ventana 'CPPIND001.tmp - Notepad' está abierta (Timeout: {timeout}s)...")
        
        inicio = time.time()
        while time.time() - inicio < timeout:
            try:
                # Buscamos usando el backend win32 y el título exacto que nos dio el diagnóstico
                self.ventana_tmp = Desktop(backend="win32").window(title="CPPIND001.tmp - Notepad")
                
                if self.ventana_tmp.exists():
                    print("-> [OK] ¡Ventana 'CPPIND001.tmp - Notepad' detectada con éxito!")
                    return True
            except Exception:
                pass
            time.sleep(1)
            
        print("-> [ALERTA] No se pudo encontrar la ventana del Bloc de notas.")
        return False

    def cerrar(self):
        """
        Cierra de forma limpia la ventana del Bloc de notas.
        """
        if self.ventana_tmp and self.ventana_tmp.exists():
            try:
                print("Enviando comando de cierre a la ventana...")
                self.ventana_tmp.close()
                print("Ventana 'CPPIND001.tmp - Notepad' cerrada exitosamente.")
            except Exception as e:
                print(f"Fallo .close(), aplicando fuerza bruta (Alt+F4): {e}")
                self.ventana_tmp.set_focus()
                self.ventana_tmp.type_keys("%{F4}")
        else:
            print("No se pudo cerrar la ventana porque no está activa o ya no existe.")