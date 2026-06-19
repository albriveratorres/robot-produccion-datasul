from core.app_manager import AppManager
from pages.login_dialog import LoginDialog
from pages.base_page import BasePage
from config.settings import (
    DATASUL_USER,
    DATASUL_PASSWORD,
    TRANSACCION_NUM_REPORTE_PRODUCCION
)
from pages.produccion_page import ProduccionPage
from pages.ejecutar_programa_page import EjecutarProgramaPage
from pages.mensaje_page import MensajePage
from pages.indicadores_produccion_page import IndicadoresProduccionPage
from pages.cerrar_txt_CPPIND001_page import CerrarTxtCPPIND001Page
from pages.proceso_reporte_page import ProcesoReportePage
import time


def main():

    # Iniciar aplicación
    datasul = AppManager()

    if not datasul.start():
        return


    # Login
    login = LoginDialog(datasul.window)

    login.login(
        DATASUL_USER,
        DATASUL_PASSWORD
    )


    # Esperar sistema principal
    if not datasul.esperar_menu_principal():
        return


    print("Sistema listo para trabajar")


    # Ventana principal
    base = BasePage(
        datasul.window
    )


    # Abrir módulo Manufactura
    base.abrir_manufactura()

    base.abrir_produccion()

    produccion = ProduccionPage(
        datasul.window
    )
    if not produccion.esperar_pantalla():
        return


    print("Producción lista para trabajar")
    if not produccion.abrir_opciones():
        return

    produccion.ejecutar_programa()

    ejecutar = EjecutarProgramaPage()


    if not ejecutar.esperar_pantalla():
        return


    ejecutar.inspeccionar_controles()
    ejecutar.escribir_programa(TRANSACCION_NUM_REPORTE_PRODUCCION)
    ejecutar.aceptar()

    #esto elimina el primer mensaje de error un pop_up
    mensaje = MensajePage()
    mensaje.buscar_boton_ok()
    mensaje.cerrar_popup()

    mensaje2 = MensajePage()

    mensaje2.buscar_boton_ok()
    mensaje2.cerrar_popup()


    indicadores = IndicadoresProduccionPage()
    
    handles_iniciales = {
        v.handle for v in datasul.obtener_ventanas()
    }
    
    print("\n=== HANDLES INICIALES ===")

    for h in handles_iniciales:
        print(h)


    indicadores.click_ejecutar()
    
    proceso = ProcesoReportePage(
    datasul,
    handles_iniciales
    )

    ventana_final = proceso.esperar_proceso()

    if not ventana_final:
        print("Error esperando la finalización del reporte")
        return


    # Cerrar el ProAlertBox final
    try:
        boton_ok = ventana_final.child_window(
            class_name="Button"
        )

        boton_ok.click()

        print("✔ Mensaje final cerrado")

    except Exception as e:
        print(f"Error cerrando mensaje final: {e}")
        return



    # Espera el ciclo del reporte
    # proceso = ProcesoReportePage(datasul)

    # if not proceso.esperar_proceso():
    #     print("Error esperando el proceso")
    #     return

    cerrar_txt = CerrarTxtCPPIND001Page(
        datasul.window
    )

    # for i in range(30):
    #     #se checa que se este ejecutando el reporte
    #     #print(f"Intento {i}")
    #     datasul.inspeccionar_ventanas()
    #     time.sleep(1)

    #datasul.inspeccionar_ventanas()
    #datasul.inspeccionar_uia()


if __name__ == "__main__":
    main()