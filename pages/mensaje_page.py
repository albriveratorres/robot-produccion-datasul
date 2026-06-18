from pywinauto import Desktop
from pywinauto.keyboard import send_keys
from pywinauto.mouse import click
import time


class MensajePage:

    def __init__(self):
        pass

    def cerrar_popup(self):

        ventanas = Desktop(backend="uia").windows()

        for v in ventanas:

            try:
                titulo = v.window_text().strip().lower()
                clase = v.friendly_class_name()

                # ❌ ignorar ruido del sistema
                if any(x in titulo for x in ["visual studio", "edge", "chrome"]):
                    continue

                if not titulo:
                    continue

                # 🎯 detectar popups relevantes
                if (
                    "error" in titulo or
                    "mensaje" in titulo or
                    "stack trace" in titulo or
                    clase in ["Dialog", "ProAlertBox", "#32770"]
                ):

                    print(f"⚠ Popup detectado: {clase} | {titulo}")

                    v.set_focus()
                    time.sleep(0.3)

                    # =========================
                    # 🔥 INTENTO 1: BOTÓN REAL
                    # =========================
                    try:
                        botones = v.descendants(control_type="Button")

                        for b in botones:

                            texto = b.window_text().strip().lower()

                            if texto in ["ok", "aceptar", "accept"]:

                                print(f"🔘 Botón encontrado: {texto}")

                                try:
                                    b.click_input()
                                    print("✔ click_input OK")
                                    return True
                                except:
                                    pass

                                try:
                                    b.invoke()
                                    print("✔ invoke OK")
                                    return True
                                except:
                                    pass

                    except:
                        pass

                    # =========================
                    # 🔥 INTENTO 2: ENTER (CLAVE DATASUL)
                    # =========================
                    try:
                        send_keys("{ENTER}")
                        print("✔ ENTER enviado")
                        return True
                    except:
                        pass

                    # =========================
                    # 🔥 INTENTO 3: CLICK CENTRO (FALLBACK OPENEDGE)
                    # =========================
                    try:
                        rect = v.rectangle()
                        click(coords=(rect.mid_point().x, rect.mid_point().y))
                        print("✔ click por coordenadas")
                        return True
                    except:
                        pass

            except:
                pass

        return False
    
    def buscar_boton_ok(self):
        ventanas = Desktop(backend="uia").windows()

        for ventana in ventanas:
            try:
                posibles = ventana.descendants()

                for b in posibles:
                    texto = (b.window_text() or "").strip().lower()

                    if b.control_type() == "Button" and texto in ["ok", "aceptar", "accept"]:
                        b.click_input()
                        print("✔ OK cerrado")
                        return True

            except:
                pass

        return False