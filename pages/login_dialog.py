import time


class LoginDialog:

    def __init__(self, window):
        self.window = window


    def login(self, usuario, password):

        print("\n🔐 Iniciando login Datasul...")

        edits = self.window.descendants(
            class_name="Edit"
        )

        campo_usuario = edits[2]
        campo_password = edits[0]


        # Usuario
        campo_usuario.click_input()
        time.sleep(0.3)
        campo_usuario.type_keys(
            usuario,
            with_spaces=True
        )


        # Password
        campo_password.click_input()
        time.sleep(0.3)
        campo_password.type_keys(
            password,
            with_spaces=True
        )


        time.sleep(0.3)


        # Botón OK
        botones = self.window.descendants(
            class_name="Button"
        )

        for boton in botones:

            if boton.window_text() == "OK":

                boton.click_input()

                print("✔ Login enviado")
                return


        print("No se encontró el botón OK")