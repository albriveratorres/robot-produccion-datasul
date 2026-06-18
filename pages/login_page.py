class LoginPage:

    def __init__(self, window):
        self.window = window


    def login(self, usuario, password):

        edits = self.window.descendants(
            control_type="Edit"
        )

        edits[2].set_edit_text(usuario)
        edits[0].set_edit_text(password)


    def inspeccionar_controles(self):

        for c in self.window.descendants():
            try:
                print(
                    c.element_info.control_type,
                    c.window_text()
                )
            except Exception:
                pass


    def inspeccionar_edits(self):

        edits = self.window.descendants(
            control_type="Edit"
        )

        for i, edit in enumerate(edits):
            try:
                print(
                    f"Edit[{i}] -> "
                    f"Texto: '{edit.window_text()}' "
                    f"Posición: {edit.rectangle()}"
                )
            except Exception as e:
                print(e)