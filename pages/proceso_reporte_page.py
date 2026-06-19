import time


class ProcesoReportePage:

    def __init__(self, datasul):
        self.datasul = datasul


    def esperar_proceso(self, timeout=300):

        print("Esperando ejecución del reporte...")

        inicio = time.time()
        proceso_iniciado = False

        while time.time() - inicio < timeout:

            for ventana in self.datasul.obtener_ventanas():

                try:
                    clase = ventana.class_name()
                    titulo = ventana.window_text()

                    # El reporte está corriendo
                    if (
                        clase == "ProFrame"
                        and "Iniciando" in titulo
                    ):
                        if not proceso_iniciado:
                            print("✔ Reporte iniciado")

                        proceso_iniciado = True


                    # El reporte terminó y regresó a CPPIND001
                    if (
                        proceso_iniciado
                        and clase == "ProMainWin"
                        and "Indicadores de Produccion - CPPIND001" in titulo
                    ):
                        print("✔ Reporte terminado")
                        return True


                except Exception:
                    pass

            time.sleep(0.5)

        print("❌ Timeout esperando el reporte")
        return False