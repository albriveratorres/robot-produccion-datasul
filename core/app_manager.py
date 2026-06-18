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

            # Ejecutar Datasul
            subprocess.Popen(
                DATASUL_BAT,
                shell=True
            )

            print("Esperando proceso prowin32...")

            # Esperar proceso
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


            # Esperar ventana Login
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


    def close(self):

        try:

            if self.window:
                self.window.close()

        except Exception as e:

            print(
                f"Error cerrando Datasul: {e}"
            )