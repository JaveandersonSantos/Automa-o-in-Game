# Fazenda: Platação de Rabanete

import pyautogui as py
import time

# 1 Passo: (Localização das coisas ):
# Deixar o boneco na primeira plantação de rabanete, com regador e as sementes na mochila
# O inventário esta aberto e combrindo a primeira pedrinha
# RABANETE NO PRIMEIRO SLOT E REGADOR NO ULTIMO

# 2 Passo: Clicar no Edge
py.sleep (2)
py.moveTo (x=1055, y=1042, duration=0.5) # Ato de ir até no Edge
py.click (x=1055, y=1042) # Clicar no Edge
py.sleep (2)

# 3 Passo: Clicar na semente de rabanete e equipar ela

py.moveTo (x=162, y=395, duration=0.5) # Ato de mover o mouse ate o rabanete no inventário
py.click (x=162, y=395)
py.sleep (1)

# 4 Passo: Começar a plantar os rabenetes

# Primeira terra
py.moveTo (x=417, y=725, duration=0.5) # Ato de mover o mouse ate a 1 terra
py.doubleClick (x=417, y=725) # Ato de clicar na terra para plantar o rabanete
py.sleep (0.5)
# Segunda terra
py.moveTo (x=459, y=743, duration=0.5) # Ato de mover o mouse ate a 2 terra
py.doubleClick (x=459, y=743) # Ato de clicar na terra para plantar o rabanete
py.sleep (0.5)
# Terceira terra
py.moveTo (x=422, y=763, duration=0.5) # Ato de mover o mouse ate a 3 terra
py.doubleClick (x=422, y=763) # Ato de clicar na terra para plantar o rabanete
py.sleep (0.5)
# Quarta terra
py.moveTo (x=383, y=777, duration=0.5) # Ato de mover o mouse ate a 4 terra
py.doubleClick (x=383, y=777) # Ato de clicar na terra para plantar o rabanete
py.sleep (0.5)
# Quinta terra
py.moveTo (x=344, y=761, duration=0.5) # Ato de mover o mouse ate a 5 terra
py.doubleClick (x=344, y=761) # Ato de clicar na terra para plantar o rabanete
py.sleep (0.5)

# 5 Passo: Regar as plantas

py.moveTo (x=221, y=702, duration=0.5) # Ato de mover o mouse ate o rabanete no inventário
py.click (x=221, y=702)
py.sleep (1)

# 6 Passo: agoar as platações

# Primeira terra
py.moveTo (x=417, y=725, duration=0.5) # Ato de mover o mouse ate a 1 terra
py.doubleClick (x=417, y=725) # Ato de clicar na terra para plantar o rabanete
py.sleep (0.5)
# Segunda terra
py.moveTo (x=459, y=743, duration=0.5) # Ato de mover o mouse ate a 2 terra
py.doubleClick (x=459, y=743) # Ato de clicar na terra para plantar o rabanete
py.sleep (0.5)
# Terceira terra
py.moveTo (x=422, y=763, duration=0.5) # Ato de mover o mouse ate a 3 terra
py.doubleClick (x=422, y=763) # Ato de clicar na terra para plantar o rabanete
py.sleep (0.5)
# Quarta terra
py.moveTo (x=383, y=777, duration=0.5) # Ato de mover o mouse ate a 4 terra
py.doubleClick (x=383, y=777) # Ato de clicar na terra para plantar o rabanete
py.sleep (0.5)
# Quinta terra
py.moveTo (x=344, y=761, duration=0.5) # Ato de mover o mouse ate a 5 terra
py.doubleClick (x=344, y=761) # Ato de clicar na terra para plantar o rabanete
py.sleep (0.5)

# 7 Passo: desaquipar o regador

py.moveTo (x=159, y=321, duration=0.5) # Ato de mover o mouse ate o rabanete no inventário
py.click (x=159, y=321)
py.sleep (1)

# 8 Passo: Esperar as plantações crescerem e colhe-las 

py.sleep (60)
# Primeira terra
py.moveTo (x=417, y=725, duration=0.5) # Ato de mover o mouse ate a 1 terra
py.doubleClick (x=417, y=725) # Ato de clicar na terra para plantar o rabanete
py.sleep (0.5)
# Segunda terra
py.moveTo (x=459, y=743, duration=0.5) # Ato de mover o mouse ate a 2 terra
py.doubleClick (x=459, y=743) # Ato de clicar na terra para plantar o rabanete
py.sleep (0.5)
# Terceira terra
py.moveTo (x=422, y=763, duration=0.5) # Ato de mover o mouse ate a 3 terra
py.doubleClick (x=422, y=763) # Ato de clicar na terra para plantar o rabanete
py.sleep (0.5)
# Quarta terra
py.moveTo (x=383, y=777, duration=0.5) # Ato de mover o mouse ate a 4 terra
py.doubleClick (x=383, y=777) # Ato de clicar na terra para plantar o rabanete
py.sleep (0.5)
# Quinta terra
py.moveTo (x=344, y=761, duration=0.5) # Ato de mover o mouse ate a 5 terra
py.doubleClick (x=344, y=761) # Ato de clicar na terra para plantar o rabanete
py.sleep (0.5)




