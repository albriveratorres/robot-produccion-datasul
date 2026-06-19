from pywinauto import Desktop
import time


class IndicadoresProduccionPage:

    def obtener_ventana(self):

        ventanas = Desktop(backend="win32").windows()

        for v in ventanas:

            try:
                if v.class_name() != "ProMainWin":
                    continue

                texto = v.window_text()

                controles = v.descendants()

                tiene_ejecutar = False
                tiene_rtf = False
                tiene_destino = False

                for c in controles:

                    txt = (c.window_text() or "").lower()

                    if "ejecutar" in txt:
                        tiene_ejecutar = True

                    if "rtf" in txt:
                        tiene_rtf = True

                    if "destino" in txt:
                        tiene_destino = True

                # 🎯 ESTA ES TU PANTALLA REAL
                if tiene_ejecutar and tiene_rtf and tiene_destino:

                    print("✔ Ventana Indicadores detectada")
                    return v

            except:
                pass

        return None
    
    def click_ejecutar(self):

        ventana = self.obtener_ventana()

        if not ventana:
            print("❌ No encontrada")
            return False

        ventana.set_focus()
        time.sleep(0.5)

        botones = ventana.descendants()

        for b in botones:

            txt = (b.window_text() or "").lower()

            if "ejecutar" in txt:

                try:
                    b.click_input()
                    print("✔ CLICK Ejecutar")
                    return True
                except:
                    pass

                try:
                    b.invoke()
                    print("✔ INVOKE Ejecutar")
                    return True
                except:
                    pass

        return False