import psutil
import subprocess
import time

from pywinauto import Desktop
from config.settings import DATASUL_BAT, TIMEOUT


class AppManager:

    def __init__(self):
        self.window = None
        self.pid = None


    def start(self):
        try:

            subprocess.Popen(
                DATASUL_BAT,
                shell=True
            )

            print("Esperando proceso prowin32...")

            inicio = time.time()

            while time.time() - inicio < TIMEOUT:

                for proceso in psutil.process_iter(
                    ["pid", "name"]
                ):

                    nombre = proceso.info["name"]

                    if (
                        nombre and
                        nombre.lower() == "prowin32.exe"
                    ):
                        self.pid = proceso.info["pid"]
                        break

                if self.pid:
                    break

                time.sleep(1)


            if not self.pid:
                print("No se encontró prowin32.exe")
                return False


            print(f"Proceso encontrado PID: {self.pid}")
            print("Esperando Login de Datasul...")


            inicio = time.time()

            while time.time() - inicio < TIMEOUT:

                ventanas = Desktop(
                    backend="win32"
                ).windows(
                    process=self.pid
                )


                for ventana in ventanas:

                    try:

                        if (
                            ventana.class_name() == "ProFrame"
                            and "Login del Usuario" in ventana.window_text()
                        ):

                            self.window = ventana

                            print("Login Datasul detectado ✔")
                            print(
                                "Título:",
                                ventana.window_text()
                            )

                            return True

                    except Exception:
                        pass


                time.sleep(1)


            print("No apareció el Login de Datasul")
            return False


        except Exception as e:

            print(
                f"Error iniciando Datasul: {e}"
            )

            return False


    def esperar_menu_principal(self):

        print("\nEsperando menú principal de Datasul...")

        inicio = time.time()

        while time.time() - inicio < TIMEOUT:

            ventanas = Desktop(
                backend="win32"
            ).windows(
                process=self.pid
            )


            for ventana in ventanas:

                try:

                    if (
                        ventana.class_name() == "ProMainWin"
                        and ventana.window_text() == "Datasul EMS Framework"
                    ):

                        self.window = ventana

                        print("Menú principal detectado ✔")
                        print(
                            "Base:",
                            self.obtener_base()
                        )

                        return True


                except Exception:
                    pass


            time.sleep(1)


        print("No se encontró el menú principal")
        return False


    def obtener_base(self):

        try:

            controles = self.window.descendants(
                class_name="Edit"
            )


            for control in controles:

                texto = control.window_text()

                if texto:
                    return texto


        except Exception:
            pass


        return "Base desconocida"


    def inspeccionar_ventanas(self):

        ventanas = Desktop(
            backend="win32"
        ).windows(
            process=self.pid
        )


        print("\n=== VENTANAS DE DATASUL ===\n")


        for i, ventana in enumerate(ventanas):

            try:

                print(
                    f"""
Índice : {i}
Clase  : {ventana.class_name()}
Título : {ventana.window_text()}
Handle : {ventana.handle}
-----------------------------
"""
                )


                for control in ventana.descendants():

                    try:

                        print(
                            "  └─",
                            control.class_name(),
                            "|",
                            control.window_text()
                        )

                    except Exception:
                        pass


            except Exception as e:

                print(
                    f"Error inspeccionando ventana: {e}"
                )


    def close(self):

        try:

            if self.window:
                self.window.close()

        except Exception as e:

            print(
                f"Error cerrando Datasul: {e}"
            )
            
    def inspeccionar_uia(self):

        from pywinauto import Desktop

        ventanas = Desktop(
            backend="uia"
        ).windows(
            process=self.pid
        )

        print("\n=== INSPECCION UIA ===\n")

        for ventana in ventanas:

            print(
                "VENTANA:",
                ventana.window_text(),
                "|",
                ventana.class_name()
            )

            for control in ventana.descendants():

                try:
                    print(
                        control.class_name(),
                        "|",
                        control.window_text()
                    )
                except:
                    pass
                
    def obtener_ventanas(self):

        return Desktop(
            backend="win32"
        ).windows(
            process=self.pid
        )