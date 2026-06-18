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

    mensaje2.buscar_boton_ok
    mensaje2.cerrar_popup()
    
    #datasul.inspeccionar_ventanas()
    

if __name__ == "__main__":
    main()