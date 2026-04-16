import pyautogui as py
import time
import random

py.sleep(5)
contador = 0

while True:

    tempo_espera = random.randint (180, 240)

    # --- Primeira conta --- #

    py.moveTo(x=242, y=30, duration=0.5)
    py.click (x=242, y=30)
    py.moveTo(x=928, y=966, duration=0.5)
    py.click (x=928, y=966)
    time.sleep(0.5)
    py.write (";")
    py.press ("Enter")

    py.sleep(random.randint(15, 30))

    # --- Segunda Conta --- #

    py.moveTo(x=581, y=28, duration=0.5)
    py.click (x=581, y=28)
    py.moveTo(x=928, y=966, duration=0.5)
    py.click (x=928, y=966)
    time.sleep(0.5)
    py.write (";")
    py.press ("Enter")
    contador += 1
    print (f"Ciclo {contador} Concluído")

    time.sleep (tempo_espera)

    


