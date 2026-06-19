import time


class CerrarTxtCPPIND001Page:

    def __init__(self, window):
        self.window = window


    def esperar_popup(self, timeout=120):
        print("Esperando generación del TXT CPPIND001...")

        inicio = time.time()

        while time.time() - inicio < timeout:

            ventanas = self.window.children()

            for ventana in ventanas:
                try:
                    clase = ventana.class_name()

                    if clase == "ProAlertBox":
                        print("Se detectó un ProAlertBox")
                        self.popup = ventana
                        return True

                except Exception:
                    pass

            print(
                f"Esperando... {int(time.time() - inicio)} segundos"
            )

            time.sleep(1)

        print("Timeout esperando popup")
        return False


    def cerrar_popup(self):
        try:
            boton = self.popup.child_window(
                control_type="Button"
            )

            boton.click_input()

            print("Popup cerrado")
            return True

        except Exception as e:
            print(f"No se pudo cerrar: {e}")
            return False