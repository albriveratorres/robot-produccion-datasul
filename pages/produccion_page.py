from pages.base_page import BasePage
from pywinauto import Desktop
from pywinauto.keyboard import send_keys
import time


class ProduccionPage(BasePage):

    def __init__(self, window):
        super().__init__(window)


    def esperar_pantalla(self, timeout=20):

        print("\nEsperando pantalla Producción...")

        inicio = time.time()

        while time.time() - inicio < timeout:

            try:
                control = self.buscar_por_texto(
                    "Pachisa - PRODUCCION"
                )

                if control:
                    print("Pantalla Producción detectada ✔")
                    return True

            except Exception:
                pass

            time.sleep(1)

        print("Pantalla Producción no detectada")
        return False


    def abrir_opciones(self):

        print("\nBuscando menú Opciones con UIA...")

        try:

            ventana = Desktop(
                backend="uia"
            ).window(
                title="Producción"
            )

            ventana.set_focus()

            for control in ventana.descendants():

                try:

                    texto = control.window_text().strip()

                    if texto == "Opciones":

                        print(
                            "Encontrado:",
                            control.class_name(),
                            "|",
                            texto
                        )

                        # Mostrar posición
                        print(
                            "Rect:",
                            control.rectangle()
                        )

                        # Intento 1: click real del mouse
                        try:
                            control.click_input()
                            time.sleep(1)
                        except Exception as e:
                            print("click_input falló:", e)

                        # Intento 2: doble click
                        try:
                            control.double_click_input()
                            time.sleep(1)
                        except Exception as e:
                            print("double_click falló:", e)

                        # Intento 3: Invoke UIA
                        try:
                            control.invoke()
                            time.sleep(1)
                        except Exception as e:
                            print("invoke falló:", e)

                        print("Intentos de apertura realizados")
                        
                        return True


                except Exception:
                    pass


            print("No se encontró Opciones")
            return False


        except Exception as e:

            print(
                f"Error buscando Opciones: {e}"
            )

            return False

    def ejecutar_programa(self):

        print("\nEsperando menú Opciones...")

        time.sleep(1.5)

        print("Navegando a Ejecutar Programa...")

        for i in range(12):

            send_keys("{DOWN}")

            print(f"DOWN {i + 1}/11")

            time.sleep(0.5)

        send_keys("{ENTER}")

        print("Ejecutar Programa abierto ✔")