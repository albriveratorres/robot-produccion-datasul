from pages.base_page import BasePage
import time

class LogoutPage(BasePage):

    def __init__(self, window):
        # Heredamos el acceso a self.window, enviar_teclas() y esperar() de BasePage
        super().__init__(window)

    def ejecutar_logout(self):
        """
        Ejecuta la secuencia de comandos por teclado para cerrar sesión de forma limpia.
        """
        print("\nIniciando secuencia de Logout en Datasul...")

        try:
            # 1. Asegurar el foco en el menú principal
            self.window.set_focus()
            self.esperar(0.5)

            # 2. Activar la barra de menús principal (Equivalente a presionar ALT)
            print("Activando barra de menús...")
            self.enviar_teclas("%")
            self.esperar(0.5)

            # 3. Moverse al primer menú (Generalmente Archivo, Sistema o el botón Datasul)
            # Nota: Si el menú de salida requiere moverse a la izquierda o derecha, 
            # puedes replicar la lógica de 'abrir_manufactura' ajustando las flechas.
            print("Navegando hacia la opción de salida...")
            self.enviar_teclas("{ENTER}") 
            self.esperar(0.5)

            # 4. Desplazarse hacia abajo en la lista hasta la opción 'Salir / Logoff'
            # Ajusta el rango si la opción se encuentra más abajo o más arriba
            pasos_hacia_abajo = 5 
            for i in range(pasos_hacia_abajo):
                self.enviar_teclas("{DOWN}")
                self.esperar(0.2)

            # 5. Confirmar la acción de salida
            print("Confirmando salida de la sesión...")
            self.enviar_teclas("{ENTER}")
            self.esperar(1)

            print("✔ Secuencia de Logout enviada.")
            return True

        except Exception as e:
            print(f"❌ Error durante la secuencia de Logout: {e}")
            return False