from pywinauto import Desktop
import time

class CerrarIndicadoresPage:

    def obtener_ventana(self):
        """
        Reutiliza tu lógica inteligente de detección mediante controles clave
        para asegurar que estamos apuntando a la ventana correcta.
        """
        ventanas = Desktop(backend="win32").windows()

        for v in ventanas:
            try:
                if v.class_name() != "ProMainWin":
                    continue

                controles = v.descendants()

                tiene_ejecutar = False
                tiene_rtf = False
                tiene_destino = False

                for c in controles:
                    txt = (c.window_text() or "").lower()

                    if "ejecutar" in txt:
                        tiene_ejecutar = True
                    if "rtf" in txt:
                        tiene_rtf = True
                    if "destino" in txt:
                        tiene_destino = True

                # Si cumple las condiciones, es nuestra pantalla de Indicadores
                if tiene_ejecutar and tiene_rtf and tiene_destino:
                    return v

            except:
                pass

        return None

    def cerrar_ventana(self):
        """
        Busca el botón de salida (Cancelar/Salir/Fechar) o fuerza el cierre de la ventana.
        """
        ventana = self.obtener_ventana()

        if not ventana:
            print("❌ No se encontró la ventana de Indicadores de Producción para cerrar.")
            return False

        ventana.set_focus()
        time.sleep(0.5)

        botones = ventana.descendants()

        # 1. Intentar buscar un botón clásico de salida en el formulario
        for b in botones:
            txt = (b.window_text() or "").lower()
            
            # Agregamos variantes comunes en Datasul (español y portugués)
            if "cancelar" in txt or "salir" in txt or "fechar" in txt:
                try:
                    b.click_input()
                    print(f"✔ Ventana Indicadores cerrada mediante botón '{b.window_text()}'")
                    return True
                except:
                    pass
                
                try:
                    b.invoke()
                    print(f"✔ Ventana Indicadores cerrada mediante invoke de '{b.window_text()}'")
                    return True
                except:
                    pass

        # 2. Si no encuentra o falla el botón, aplicamos el método estándar de cierre sobre el wrapper
        try:
            print("⚠ Botón de salida no interactivo, cerrando via .close()...")
            ventana.close()
            print("✔ Ventana Indicadores cerrada con éxito usando .close()")
            return True
        except Exception as e:
            print(f"❌ Error al intentar cerrar con .close(): {e}")
            
            # 3. Último recurso: Alt + F4
            try:
                print("Fuerza bruta: Enviando Alt+F4...")
                ventana.type_keys("%{F4}")
                print("✔ Alt+F4 enviado a Indicadores.")
                return True
            except:
                pass

        return False