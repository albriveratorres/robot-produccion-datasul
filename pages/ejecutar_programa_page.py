from pages.base_page import BasePage
from pywinauto import Desktop
import time


class EjecutarProgramaPage(BasePage):

    def __init__(self):
        self.window = None


    def esperar_pantalla(self, timeout=20):

        print("\nEsperando Ejecutar Programa...")

        inicio = time.time()

        while time.time() - inicio < timeout:

            try:

                ventana = Desktop(
                    backend="uia"
                ).window(
                    title="Producción"
                )

                for control in ventana.descendants():

                    try:

                        texto = control.window_text()

                        if "Ejecutar Programa" in texto:

                            self.window = control

                            print(
                                "Ejecutar Programa detectado ✔"
                            )

                            print(
                                "Título:",
                                texto
                            )

                            return True

                    except Exception:
                        pass

            except Exception:
                pass

            time.sleep(1)

        print("No se detectó Ejecutar Programa")
        return False


    def inspeccionar_controles(self):

        print("\n=== CONTROLES EJECUTAR PROGRAMA ===")

        for i, control in enumerate(self.window.descendants()):

            try:

                print(
                    i,
                    "|",
                    control.class_name(),
                    "|",
                    control.window_text()
                )

            except Exception:
                pass


    def escribir_programa(self, codigo):

        print(
            f"\nEscribiendo programa: {codigo}"
        )

        edits = self.window.descendants(
            control_type="Edit"
        )

        if not edits:

            raise Exception(
                "No se encontraron campos Edit"
            )


        campo = edits[0]

        campo.set_focus()

        campo.type_keys(
            codigo,
            with_spaces=True
        )

        print("Programa capturado ✔")


    def aceptar(self):

        print("\nPresionando OK")

        for control in self.window.descendants():

            try:

                if control.window_text().lower() == "ok":

                    control.click_input()

                    print(
                        "OK presionado ✔"
                    )

                    return True

            except Exception:
                pass


        print("No se encontró el botón OK")

        return False
    
    def aceptar(self):

        print("\nBuscando botón OK...")

        try:

            for control in self.window.descendants():

                try:

                    texto = control.window_text().strip().lower()

                    if texto == "ok":

                        print("Botón OK encontrado ✔")

                        control.click_input()

                        print("Botón OK presionado ✔")

                        return True

                except Exception:
                    pass


            print("No se encontró el botón OK")
            return False


        except Exception as e:

            print(
                f"Error presionando OK: {e}"
            )

            return False