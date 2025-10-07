import pyautogui
import time
import random

# ===== Variables configurables =====
intervalo = 240      # segundos entre clics 240 para 4 minutos
total_clicks = 120    # número total de clics (pon un while True para infinito) 120 a 4 minutos para 8horas
paso = 5             # píxeles a mover en cada paso
preparacion = 5      # segundos antes de empezar
# ===================================

pyautogui.FAILSAFE = True  # mueve el ratón a la esquina sup-izq para abortar

direcciones = {
    "arriba":    (0, -paso),
    "abajo":     (0,  paso),
    "izquierda": (-paso, 0),
    "derecha":   ( paso, 0),
}

print(f"Comienzo en {preparacion}s. Lleva el ratón a la zona deseada…")
time.sleep(preparacion)

# Datos de pantalla para no salirte de los límites
w, h = pyautogui.size()

for i in range(total_clicks):
    nombre_dir = random.choice(list(direcciones.keys()))
    dx, dy = direcciones[nombre_dir]

    # Posición actual y nueva, con recorte a los límites de la pantalla
    x, y = pyautogui.position()
    nx = max(0, min(w - 1, x + dx))
    ny = max(0, min(h - 1, y + dy))

    # Mover y hacer clic
    pyautogui.moveTo(nx, ny, duration=0)  # o pyautogui.moveRel(dx, dy, duration=0)
    pyautogui.click()

    print(f"Clic {i+1}: {nombre_dir} → ({nx}, {ny})")
    time.sleep(intervalo)

print("Proceso terminado.")
