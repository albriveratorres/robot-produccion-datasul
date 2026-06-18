from core.app_manager import AppManager
from pages.login_dialog import LoginDialog
from config.settings import (
    DATASUL_USER,
    DATASUL_PASSWORD
)


def main():

    datasul = AppManager()

    if not datasul.start():
        return

    login = LoginDialog(datasul.window)

    login.login(
        DATASUL_USER,
        DATASUL_PASSWORD
    )

if __name__ == "__main__":
    main()