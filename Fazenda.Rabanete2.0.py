import pyautogui as py
import time

# 2 Passo: Clicar no Edge
py.sleep (5)
#py.moveTo (x=1055, y=1042, duration=0.5) # Ato de ir até no Edge
#py.click (x=1055, y=1042) # Clicar no Edge
#py.sleep (2)

# Lista com os slots de rabanete
slots = [
    (162,395),
    (224,400),
    (162,460),
    (225,459),
    (160,522),
    (219,526),
    (159,581),
    (223,578),
    (159,643),
    (219,639)

]

# Coordenadas das terras
terras = [
    (417,725),
    (459,743),
    (422,763),
    (383,777),
    (344,761)
]

for slot in slots:

    # Pegar o rabanete
    x, y = slot
    py.moveTo(x, y, duration=0.5)
    py.click()
    py.sleep(1)

    # Plantar
    for terra in terras:
        tx, ty = terra
        py.moveTo(tx, ty, duration=0.5)
        py.doubleClick()
        py.sleep(0.5)

    # Equipar regador
    py.moveTo(221,702, duration=0.5)
    py.click()
    py.sleep(1)

    # Regar
    for terra in terras:
        tx, ty = terra
        py.moveTo(tx, ty, duration=0.5)
        py.doubleClick()
        py.sleep(0.5)

    # Esperar crescer
    py.sleep(55)

    # Colher
    for terra in terras:
        tx, ty = terra
        py.moveTo(tx, ty, duration=0.5)
        py.doubleClick()
        py.sleep(0.5)
