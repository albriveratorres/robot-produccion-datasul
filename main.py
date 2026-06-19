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
from pages.cerrar_indicadores_page import CerrarIndicadoresPage
from pages.cerrar_produccion_page import CerrarProduccionPage
from pages.logout_page import LogoutPage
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

    indicadores.click_ejecutar()
    
    proceso = ProcesoReportePage(
    datasul
    )

    indicadores.click_ejecutar()

    indicadores.click_ejecutar()

    print("Esperando 75 segundos a que termine la generación del reporte...")
    time.sleep(75)

    print("Reporte terminado, iniciando fase de validación de ventanas...")

    # Instanciar el manejador de la ventana txt/tmp
    cerrar_txt = CerrarTxtCPPIND001Page(datasul.window)

    # --- DETECCIÓN DE VENTANA ABIERTA ---
    # Le damos un margen de segundos extra por si el sistema va lento
    if cerrar_txt.esta_abierta(timeout=10):
        cerrar_txt.cerrar()
    else:
        print("El flujo se detuvo: No se detectó la ventana esperada.")
        return

    print("Primera ventana procesada correctamente. Continuando con el flujo principal...")
    
    print("Iniciando cierre de la ventana Indicadores de Producción...")
    cerrar_indicadores = CerrarIndicadoresPage()
    
    if cerrar_indicadores.cerrar_ventana():
        print("Ventana de Indicadores procesada.")
    else:
        print("Hubo un problema al cerrar la ventana de Indicadores.")

    print("\nIniciando cierre de la ventana Producción...")
    
    cerrar_produccion = CerrarProduccionPage()

    if cerrar_produccion.cerrar_ventana():
        print("Módulo de Producción cerrado correctamente.")
    else:
        print("No se pudo cerrar la ventana de Producción.")

    print("\nFase de cierre terminada con éxito.")
    
    logout = LogoutPage(datasul.window)
    if logout.ejecutar_logout():
        print("✔ El robot cerró la sesión satisfactoriamente.")
    else:
        print("⚠ Atención: La secuencia de logout pudo no completarse.")
        
    
    # for i in range(30):
    #     #se checa que se este ejecutando el reporte
    #     #print(f"Intento {i}")
    #     datasul.inspeccionar_ventanas()
    #     time.sleep(1)

    datasul.inspeccionar_ventanas()
    #datasul.inspeccionar_uia()


if __name__ == "__main__":
    main()