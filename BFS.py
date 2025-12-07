import time
from collections import deque

# ==========================
# Movimentos possíveis
# ==========================
movimentos = {
    0: [1, 3],
    1: [0, 2, 4],
    2: [1, 5],
    3: [0, 4, 6],
    4: [1, 3, 5, 7],
    5: [2, 4, 8],
    6: [3, 7],
    7: [4, 6, 8],
    8: [5, 7]
}

acoes = {
    (0, 1): "R", (1, 0): "L",
    (1, 2): "R", (2, 1): "L",
    (3, 4): "R", (4, 3): "L",
    (4, 5): "R", (5, 4): "L",
    (6, 7): "R", (7, 6): "L",
    (7, 8): "R", (8, 7): "L",

    (0, 3): "D", (3, 0): "U",
    (1, 4): "D", (4, 1): "U",
    (2, 5): "D", (5, 2): "U",
    (3, 6): "D", (6, 3): "U",
    (4, 7): "D", (7, 4): "U",
    (5, 8): "D", (8, 5): "U",
}

OBJETIVO = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# ==========================
# Solvabilidade
# ==========================
def solvavel(estado):
    lista = list(estado)
    lista.remove(0)
    inversoes = 0
    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):
            if lista[i] > lista[j]:
                inversoes += 1
    return inversoes % 2 == 0

# ==========================
# Gerar vizinhos
# ==========================
def gerar_vizinhos(estado):
    zero = estado.index(0)
    viz = []
    for pos in movimentos[zero]:
        lista = list(estado)
        lista[zero], lista[pos] = lista[pos], lista[zero]
        novo = tuple(lista)
        acao = acoes[(zero, pos)]
        viz.append((novo, acao))
    return viz

# ==========================
# BFS
# ==========================
def BFS(start):
    inicio = time.time()

    fila = deque([(start, [], 0)])  # estado, caminho, profundidade
    visitados = set()
    visitados.add(start)

    expandidos = 0

    while fila:
        estado, caminho, prof = fila.popleft()

        if estado == OBJETIVO:
            return True, caminho, prof, expandidos, time.time() - inicio

        expandidos += 1

        for viz, acao in gerar_vizinhos(estado):
            if viz not in visitados:
                visitados.add(viz)
                fila.append((viz, caminho + [acao], prof + 1))

    return False, [], 0, expandidos, time.time() - inicio

# ==========================
# MAIN — Executável
# ==========================
if __name__ == "__main__":
    print("\n===== BFS — EXECUTÁVEL INDIVIDUAL =====\n")

    entrada = input("Digite os 9 números do estado inicial (ex: 1 2 3 4 5 6 7 8 0):\n> ")

    lista = list(map(int, entrada.split()))
    if len(lista) != 9:
        print("Erro: você deve digitar exatamente 9 números.")
        exit()

    estado = tuple(lista)

    print("\nEstado inicial:\n")
    print(estado[0:3])
    print(estado[3:6])
    print(estado[6:9])

    if not solvavel(estado):
        print("\n⚠️  Esse estado é IMPOSSÍVEL de resolver!")
        exit()

    print("\nRodando BFS...\n")

    found, caminho, prof, nos, tempo = BFS(estado)

    print("===== RESULTADO =====")
    print("found:", found)
    print("profundidade:", prof)
    print("nós expandidos:", nos)
    print("tempo:", tempo)
    print("caminho:", caminho)

    print("\n===== FIM =====\n")
