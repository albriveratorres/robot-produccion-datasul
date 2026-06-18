from core.app_manager import AppManager
from pages.login_dialog import LoginDialog
from pages.base_page import BasePage
from config.settings import (
    DATASUL_USER,
    DATASUL_PASSWORD
)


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


if __name__ == "__main__":
    main()