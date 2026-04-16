import pyautogui as py
import time
import random

py.FAILSAFE = True

# Tempos configurados
TEMPO_INICIAL = 5
TEMPO_MOVIMENTO = 3   
DURACAO_MINERACAO_C1 = 16 # Tempo da Conta 1
DURACAO_MINERACAO_C2 = 20 # Tempo da Conta 2

def delay(base, variacao=0.4):
    time.sleep(max(0.05, base + random.uniform(-variacao, variacao)))

def mover_suave(x, y):
    py.moveTo(x, y, duration=random.uniform(0.3, 0.6))

def clicar_duplo(x, y):
    mover_suave(x, y)
    delay(0.15)
    py.doubleClick()

# --- TROCA DE JANELAS ---
def ir_para_conta2():
    mover_suave(512, 24)
    py.click()
    delay(0.8)

def voltar_para_conta1():
    mover_suave(193, 27)
    py.click()
    delay(0.8)

# --- DADOS ---
rota_conta1 = [
    {"terra": (776, 557), "pedra": (805, 530)},
    {"terra": None,       "pedra": (731, 528)},
    {"terra": (771, 586), "pedra": (809, 604)},
    {"terra": None,       "pedra": (726, 606)},
    {"terra": None,       "pedra": (763, 624)},
    {"terra": (887, 569), "pedra": (923, 542)},
    {"terra": None,       "pedra": (923, 586)},
    {"terra": None,       "pedra": (959, 571)},
]

rota_conta2 = [
    ((1012, 542), [(968, 521), (928, 544), (971, 559)]),
    ((968, 597),  [(928, 616), (967, 634), (1003, 614)]),
    ((1125, 565), [(1162, 543), (1198, 559), (1162, 580)]),
]

print(f"Fala Seven! Iniciando modo multitarefa otimizado...")
delay(TEMPO_INICIAL)

# Variáveis de controle de estado
idx1 = 0
idx_grupo2 = 0
idx_pedra2 = 0

# Marcadores de tempo (iniciam com 0 para o primeiro clique ser imediato)
proximo_clique_c1 = 0
proximo_clique_c2 = 0

try:
    while True:
        agora = time.time()

        # --- VERIFICA SE A CONTA 1 ESTÁ LIVRE ---
        if agora >= proximo_clique_c1:
            voltar_para_conta1()
            
            etapa1 = rota_conta1[idx1]
            if etapa1["terra"]:
                clicar_duplo(*etapa1["terra"])
                delay(TEMPO_MOVIMENTO)
            
            clicar_duplo(*etapa1["pedra"])
            
            # Define quando ela estará livre de novo (agora + 17s)
            proximo_clique_c1 = time.time() + DURACAO_MINERACAO_C1
            idx1 = (idx1 + 1) % len(rota_conta1)
            
            # Após clicar na C1, já atualiza o "agora" para checar a C2
            agora = time.time()

        # --- VERIFICA SE A CONTA 2 ESTÁ LIVRE ---
        if agora >= proximo_clique_c2:
            ir_para_conta2()
            
            pos_terra, pedras = rota_conta2[idx_grupo2]
            
            if idx_pedra2 == 0:
                clicar_duplo(*pos_terra)
                delay(TEMPO_MOVIMENTO)
            
            clicar_duplo(*pedras[idx_pedra2])
            
            # Define quando ela estará livre de novo (agora + 20s)
            proximo_clique_c2 = time.time() + DURACAO_MINERACAO_C2
            
            # Atualiza índices da C2
            idx_pedra2 += 1
            if idx_pedra2 >= len(pedras):
                idx_pedra2 = 0
                idx_grupo2 = (idx_grupo2 + 1) % len(rota_conta2)

        # Pequeno descanso para não fritar o processador no loop infinito
        time.sleep(0.1)

except KeyboardInterrupt:
    print("\nOtimização parada por Seven!")