import time


class BasePage:

    def __init__(self, window):
        self.window = window


    def esperar(self, segundos=1):
        time.sleep(segundos)


    def enviar_teclas(self, teclas):

        self.window.set_focus()

        self.window.type_keys(
            teclas,
            with_spaces=True
        )

        print(f"Teclas enviadas: {teclas}")


    def abrir_manufactura(self):

        print("Abriendo menú Manufactura...")

        self.enviar_teclas("%")
        self.esperar(1)

        self.enviar_teclas("{RIGHT}")
        self.esperar(1)

        self.enviar_teclas("{RIGHT}")
        self.esperar(1)

        self.enviar_teclas("{ENTER}")

        print("Manufactura abierto ✔")


    def inspeccionar_controles(self):

        print("\nVENTANA ACTUAL")
        print("Clase:", self.window.class_name())
        print("Título:", self.window.window_text())

        print("\nCONTROLES")

        for i, control in enumerate(self.window.descendants()):
            try:
                print(
                    i,
                    control.class_name(),
                    "|",
                    control.friendly_class_name(),
                    "|",
                    control.window_text()
                )
            except Exception:
                pass


    def buscar_por_texto(self, texto):

        for control in self.window.descendants():

            try:
                if texto.lower() in control.window_text().lower():
                    return control

            except Exception:
                pass

        return None


    def click_texto(self, texto):

        control = self.buscar_por_texto(texto)

        if not control:
            raise Exception(
                f"No se encontró el control: {texto}"
            )

        control.click_input()

        print(f"Click realizado en: {texto}")


    def inspeccionar_cliente(self):

        for control in self.window.children():

            if control.class_name() == "ProClientWin":

                print("\n=== PROCLIENTWIN ===")
                print("Rectángulo:", control.rectangle())

                hijos = control.children()

                print("Cantidad de hijos:", len(hijos))

                for i, hijo in enumerate(hijos):

                    try:
                        print(
                            i,
                            hijo.class_name(),
                            "|",
                            hijo.window_text()
                        )
                    except Exception:
                        pass


    def inspeccionar_frame(self):

        for control in self.window.descendants():

            try:

                if control.class_name() == "ProFrame":

                    print("\n=== PROFRAME ENCONTRADO ===")
                    print(
                        "Rectángulo:",
                        control.rectangle()
                    )

                    hijos = control.children()

                    print(
                        "Cantidad hijos:",
                        len(hijos)
                    )

                    for i, hijo in enumerate(hijos):

                        try:
                            print(
                                i,
                                "Clase:",
                                hijo.class_name(),
                                "| Texto:",
                                hijo.window_text()
                            )

                        except Exception:
                            pass

            except Exception:
                pass
    
    def abrir_produccion(self):

        print("Abriendo Contr. Producc > Producción...")

        # Desde Manufactura bajar hasta Contr. Producc
        for _ in range(3):
            self.enviar_teclas("{DOWN}")
            self.esperar(.3)

        # Entrar al submenú Contr. Producc
        self.enviar_teclas("{RIGHT}")
        self.esperar(.3)

        # Navegar al menú Producción
        self.enviar_teclas("{DOWN}")
        self.esperar(.3)

        self.enviar_teclas("{UP}")
        self.esperar(.3)
        
        self.enviar_teclas("{ENTER}")

        print("Menú Producción abierto ✔")