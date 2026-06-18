import psutil
import time


while True:

    encontrados = []

    for proceso in psutil.process_iter(
        ['pid', 'name']
    ):
        try:
            nombre = proceso.info['name']

            if nombre and "prowin" in nombre.lower():
                encontrados.append(
                    proceso.info
                )

        except Exception:
            pass


    if encontrados:
        print("Procesos encontrados:")
        
        for p in encontrados:
            print(
                f"PID: {p['pid']} - Nombre: {p['name']}"
            )

        break

    print("Esperando prowin32.exe...")
    time.sleep(2)