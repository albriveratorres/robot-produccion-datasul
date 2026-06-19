import time


class ProcesoReportePage:

    def __init__(self, datasul, handles_iniciales):
        self.datasul = datasul
        self.handles_iniciales = handles_iniciales


    def esperar_proceso(self, timeout=300):

        print("Esperando finalización del reporte...")

        inicio = time.time()
        proceso_iniciado = False

        while time.time() - inicio < timeout:

            ventanas = self.datasul.obtener_ventanas()

            for ventana in ventanas:

                try:
                    clase = ventana.class_name()
                    titulo = ventana.window_text()
                    handle = ventana.handle

                    # Mostrar todo lo que encuentra
                    print(
                        f"Clase: {clase} | Título: {titulo} | Handle: {handle}"
                    )

                    # Detectar la ventana de proceso
                    if (
                        clase == "ProFrame"
                        and "Iniciando" in titulo
                    ):

                        print("✔ SE DETECTÓ INICIANDO")

                        proceso_iniciado = True


                    # Revisar cualquier ProAlertBox
                    if clase == "ProAlertBox":

                        print("⚠ ProAlertBox encontrado")
                        print(f"Handle: {handle}")
                        print(
                            "¿Es nuevo?:",
                            handle not in self.handles_iniciales
                        )


                    # Detectar el final del proceso
                    if (
                        proceso_iniciado
                        and clase == "ProAlertBox"
                        and handle not in self.handles_iniciales
                    ):

                        print("✔ REPORTE TERMINADO CORRECTAMENTE")
                        print(f"Handle final: {handle}")

                        return ventana


                except Exception as e:

                    print(
                        f"Error leyendo ventana: {e}"
                    )


            # Espera medio segundo antes de volver a revisar
            time.sleep(0.5)


        print("❌ Timeout esperando el fin del reporte")

        return None