import pyautogui as py
import time
import random

# SEGURANÇA: Arraste o mouse para o canto superior esquerdo para PARAR.
py.FAILSAFE = True

# ==========================================
# 1. CONFIGURAÇÕES E LIMITES
# ==========================================
TEMPO_QUEBRA_BASE = 15
pedras_quebradas_total = 0
pedras_para_manutencao = 0

LIMITE_PICARETA = 400  
LIMITE_POCAO = 650     
CICLO_8_PEDRAS = 8

# ==========================================
# 2. FUNÇÕES COM RITMO HUMANO (RANDOM)
# ==========================================

def pausa_curta():
    """Pequena oscilação entre ações"""
    time.sleep(random.uniform(0.15, 0.35))

def mover_e_clicar(x, y, duplo=False, duracao=0.3):
    # Desvio de até 1 pixels para nunca clicar no mesmo ponto exato
    alvo_x = x + random.randint(-1, 1)
    alvo_y = y + random.randint(-1, 1)
    
    # Velocidade de movimento varia levemente
    vel = duracao + random.uniform(0.0, 0.15)
    py.moveTo(alvo_x, alvo_y, duration=vel)
    
    pausa_curta()
    if duplo:
        py.doubleClick()
    else:
        py.click()
    pausa_curta()

def clicar_duplo_pilha(x, y, vezes):
    """Move itens usando cliques duplos com tempo variado"""
    py.moveTo(x, y, duration=0.2)
    for _ in range(vezes):
        py.doubleClick()
        time.sleep(random.uniform(0.8, 0.9))

def clicar_unitario_seguro(x, y, vezes):
    """Tira os 29 itens com ritmo irregular para evitar detecção"""
    py.moveTo(x, y, duration=0.2)
    for _ in range(vezes):
        py.click()
        # Intervalo humano: ora mais rápido, ora mais devagar
        time.sleep(random.uniform(0.21, 0.29))

# ==========================================
# 3. ROTINAS DE MANUTENÇÃO
# ==========================================

def ir_ao_armazem_e_filtro():
    print("--- [DEPÓSITO] Iniciando limpeza e filtro ---")
    mover_e_clicar(x=1081, y=477) 
    time.sleep(random.uniform(2.0, 2.5))
    
    slots = [(224,400), (162,460), (225,459), (160,522), (219,526), (159,581), (223,578), (159,643)]
    minerios = {"carvao": (592,446), "enxofre": (657,447), "cobre": (533,500), "prata": (598,506), "ouro": (660,504)}

    for s in slots: clicar_duplo_pilha(s[0], s[1], 20)
    time.sleep(1)
    
    clicar_duplo_pilha(*minerios["carvao"], 18) 
    time.sleep(0.2)
    clicar_unitario_seguro(*minerios["carvao"], 2) 
    time.sleep(0.2)
    clicar_duplo_pilha(*minerios["enxofre"], 18) 
    time.sleep(0.2)
    clicar_unitario_seguro(*minerios["enxofre"], 2)
    time.sleep(0.2)
    clicar_unitario_seguro(*minerios["cobre"], 2)  
    time.sleep(0.2)
    clicar_duplo_pilha(*minerios["prata"], 18) 
    time.sleep(0.2)
    clicar_unitario_seguro(*minerios["prata"], 2)   
    time.sleep(0.2)
    clicar_unitario_seguro(*minerios["ouro"], 2)    
    time.sleep(0.2)

    time.sleep(1.5)

    # ... continuação do seu código
    for i, s in enumerate(slots):
        # Pula os slots onde você já deixou apenas 1 unidade manualmente
        if i in [1, 3, 4, 6, 7]: # Ajuste esses números conforme a ordem da sua mochila
            print(f"Slot {i} já está pronto, pulando...")
            continue
            
        # Para os slots que NÃO estão na lista acima, ele tira os 29
        print(f"Ajustando excesso no Slot {i}...")
        clicar_unitario_seguro(s[0], s[1], 28)
        time.sleep(random.uniform(0.4, 0.6))

    print("--- [DEPÓSITO] Inventário Arrumado com Sucesso! ---")

def renovar_equipamento():
    print("--- [FERREIRO] Comprando Picareta ---")
    mover_e_clicar(1041, 266) 
    time.sleep(random.uniform(5.0, 6.0))
    mover_e_clicar(1278, 494) 
    time.sleep(1)
    mover_e_clicar(163, 401, duplo=True) 
    mover_e_clicar(1334, 381) # Fecha
    print("--- [FERREIRO] Picareta Equipada ---")

def renovar_pocao():
    print("--- [FERREIRO] Fazendo Poção ---")
    mover_e_clicar(1042, 265)
    time.sleep(random.uniform(5.0, 6.0))
    mover_e_clicar(959, 429) # Aba poções
    time.sleep(1)
    mover_e_clicar(1267, 712) # Fabricar
    time.sleep(2)
    mover_e_clicar(1334, 381) # Fecha
    mover_e_clicar(224, 400, duplo=True) # Equipa poção no Slot 2
    time.sleep(1)
    mover_e_clicar(100, 320) # Usa poção
    print("--- [FERREIRO] Poção Ativada ---")

def arrumacao_do_inventario():
    print("--- [DEPÓSITO] Iniciando Arumação do inventário ---")
    mover_e_clicar(x=1081, y=477) 
    time.sleep(random.uniform(3.0, 3.5))
    
    slots = [(224,400), (162,460), (225,459), (160,522), (219,526), (159,581), (223,578), (159,643)]
    minerios = {"carvao": (592,446), "enxofre": (657,447), "cobre": (533,500), "prata": (598,506), "ouro": (660,504)}

    
    clicar_duplo_pilha(*minerios["carvao"], 18) 
    time.sleep(0.2)
    clicar_unitario_seguro(*minerios["carvao"], 2) 
    time.sleep(0.2)
    clicar_duplo_pilha(*minerios["enxofre"], 18) 
    time.sleep(0.2)
    clicar_unitario_seguro(*minerios["enxofre"], 2)
    time.sleep(0.2)
    clicar_unitario_seguro(*minerios["cobre"], 2)  
    time.sleep(0.2)
    clicar_duplo_pilha(*minerios["prata"], 18) 
    time.sleep(0.2)
    clicar_unitario_seguro(*minerios["prata"], 2)   
    time.sleep(0.2)
    clicar_unitario_seguro(*minerios["ouro"], 2)    
    time.sleep(0.2)

    time.sleep(1.5)

    # ... continuação do seu código
    for i, s in enumerate(slots):
        # Pula os slots onde você já deixou apenas 1 unidade manualmente
        if i in [1, 3, 4, 6, 7]: # Ajuste esses números conforme a ordem da sua mochila
            print(f"Slot {i} já está pronto, pulando...")
            continue
            
        # Para os slots que NÃO estão na lista acima, ele tira os 29
        print(f"Ajustando excesso no Slot {i}...")
        clicar_unitario_seguro(s[0], s[1], 28)
        time.sleep(random.uniform(0.4, 0.6))

    print("--- [DEPÓSITO] Inventário Arrumado com Sucesso! ---")

# ==========================================
# 4. LOOP PRINCIPAL
# ==========================================

print("Seven, o bot completo inicia em 5 segundos!")
time.sleep(5)

#arrumacao_do_inventario()

try:
    while True:
        # Tempo de quebra varia a cada volta para não ser exato
        espera_real = TEMPO_QUEBRA_BASE + random.uniform(0.1, 0.8)
        print(f"Iniciando ciclo. Total: {pedras_quebradas_total} pedras.")

        # --- ROTA DAS 8 PEDRAS ---
        coords_pedras = [
            (776, 557, 805, 530, True),  # Pedra 1 (Terra_X, Terra_Y, Pedra_X, Pedra_Y, Precisa_Terra)
            (0, 0, 731, 528, False),     # Pedra 2 (Direto na pedra)
            (771, 586, 809, 604, True),  # Pedra 3
            (0, 0, 726, 606, False),     # Pedra 4
            (0, 0, 763, 624, False),     # Pedra 5
            (887, 569, 923, 542, True),  # Pedra 6
            (0, 0, 923, 586, False),     # Pedra 7
            (0, 0, 959, 571, False)      # Pedra 8
        ]

        for p in coords_pedras:
            if p[4]: # Se precisa clicar na terra antes
                mover_e_clicar(p[0], p[1])
                time.sleep(random.uniform(2.8, 3.3))
            
            mover_e_clicar(p[2], p[3], duplo=True)
            time.sleep(espera_real)

        # Atualiza Contadores
        pedras_quebradas_total += CICLO_8_PEDRAS
        pedras_para_manutencao += CICLO_8_PEDRAS

        # Checagens
        if pedras_para_manutencao >= LIMITE_PICARETA:
            ir_ao_armazem_e_filtro()
            renovar_equipamento()
            pedras_para_manutencao = 0

        if pedras_quebradas_total >= LIMITE_POCAO:
            renovar_pocao()
            pedras_quebradas_total = 0

except KeyboardInterrupt:
    print("\n[STOP] Bot desligado.")