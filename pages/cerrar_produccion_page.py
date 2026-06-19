from pywinauto import Desktop
import time

class CerrarProduccionPage:

    def obtener_ventana(self, timeout=10):
        """
        Busca la ventana de Producción en el escritorio usando el backend UIA,
        tal como lo hace tu archivo original.
        """
        print(f"Buscando ventana de 'Producción' para proceder al cierre...")
        inicio = time.time()
        
        while time.time() - inicio < timeout:
            try:
                # Buscamos la ventana por su título utilizando backend UIA
                ventana = Desktop(backend="uia").window(title="Producción")
                
                if ventana.exists():
                    return ventana
            except Exception:
                pass
            time.sleep(1)
            
        return None

    def cerrar_ventana(self):
        """
        Pone el foco en la ventana de Producción y la cierra de forma segura.
        """
        ventana = self.obtener_ventana()

        if not ventana:
            print("❌ No se encontró la ventana de Producción activa.")
            return False

        try:
            ventana.set_focus()
            time.sleep(0.5)
        except Exception as e:
            print(f"Aviso al dar foco a la ventana: {e}")

        # Intentar buscar controles comunes de salida ("Salir", "Cancelar", o la "X")
        controles = ventana.descendants()
        for c in controles:
            try:
                txt = (c.window_text() or "").strip().lower()
                
                # Buscamos botones clásicos de salida en Datasul
                if txt in ["salir", "cancelar", "fechar", "encerrar"]:
                    print(f"Se encontró el control de salida: '{c.window_text()}'")
                    try:
                        c.click_input()
                        print("✔ Ventana Producción cerrada con click_input.")
                        return True
                    except:
                        c.invoke()
                        print("✔ Ventana Producción cerrada con invoke.")
                        return True
            except Exception:
                pass

        # Si no encontramos un botón con texto explícito, usamos el cierre nativo del contenedor
        try:
            print("Cerrando ventana mediante comando .close()...")
            ventana.close()
            print("✔ Ventana Producción cerrada exitosamente.")
            return True
        except Exception as e:
            print(f"No se pudo cerrar con .close(): {e}")
            
            # Última alternativa: Forzar cierre del sistema operativo con Alt + F4
            try:
                print("Enviando Alt+F4 para forzar el cierre...")
                ventana.type_keys("%{F4}")
                print("✔ Alt+F4 enviado a la ventana Producción.")
                return True
            except Exception as ex:
                print(f"❌ Fallaron todos los intentos de cierre: {ex}")
                
        return False