import pyautogui as py
import time
import random
#(Tem que deixar a seta da lateral esquerda fechada e no final do cantinho)

py.sleep (5)
# 1 Passo: Fica na parte onde guardas os minérios - COM A PICARETA NA MÃO

while True: 
    
    # Primeira Pedra - Tem que se mover
    py.moveTo(x=776, y=557, duration=0.4) # mover mouese até na primeira terra
    py.click (x=776, y=557) # Clicar na terra
    py.sleep (3)
    py.moveTo(x=805, y=530, duration=0.2) # Mover mouse ate a primeira pedra perto do boneco
    py.doubleClick(x=805, y=530) # Clicar na pedra
    py.sleep (17) # Tempo para quebrar a pedra

    # Segunda Pedra
    py.moveTo(x=731, y=528, duration=0.2) # movimentação do mouse ate a proxima terra
    py.doubleClick(x=731, y=528) # Clicar na terra
    py.sleep (17) # Tempo para quebrar a pedra 

    # Terceira Pedra - Tem que se mover
    py.moveTo(x=771, y=586, duration=0.2) # movimentação do mouse ate a proxima terra
    py.doubleClick(x=771, y=586) # Clicar na terra
    py.sleep (3)
    py.moveTo(x=809, y=604, duration=0.2) # movimentação do mouse ate a proxima pedra
    py.doubleClick(x=809, y=604) # Clicar na pedra
    py.sleep (17) # Tempo de espera

    # Quarta Pedra
    py.moveTo(x=726, y=606, duration=0.2) # movimentação do mouse ate a proxima pedra
    py.doubleClick(x=726, y=606) # Clicar na pedra
    py.sleep (17) # Tempo de espera

    # Quinta Pedra
    py.moveTo(x=763, y=624, duration=0.2) # movimentação do mouse ate a proxima pedra
    py.doubleClick(x=763, y=624) # Clicar na pedra
    py.sleep (17) # Tempo de espera

    # Sexta Pedra - Tem que se Mover
    py.moveTo(x=887, y=569, duration=0.2) # movimentação do mouse ate a proxima terra
    py.doubleClick(x=887, y=569) # Clicar na terra
    py.sleep (3)
    py.moveTo(x=923, y=542, duration=0.2) # movimentação do mouse ate a proxima pedra
    py.doubleClick(x=923, y=542) # Clicar na pedra
    py.sleep (17) # Tempo de espera

    # Sétima Pedra
    py.moveTo(x=923, y=586, duration=0.2) # movimentação do mouse ate a proxima pedra
    py.doubleClick(x=923, y=586) # Clicar na pedra
    py.sleep (17) # Tempo de espera

    # Oitava Pedra
    py.moveTo(x=959, y=571, duration=0.2) # movimentação do mouse ate a proxima pedra
    py.doubleClick(x=959, y=571) # Clicar na pedra
    py.sleep (17) # Tempo de espera






    