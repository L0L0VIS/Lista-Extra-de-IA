import math
import heapq
import time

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
# Heurísticas
# ==========================
def h_manhattan(estado):
    total = 0
    for idx, valor in enumerate(estado):
        if valor == 0:
            continue
        objetivo = OBJETIVO.index(valor)
        x1, y1 = divmod(idx, 3)
        x2, y2 = divmod(objetivo, 3)
        total += abs(x1 - x2) + abs(y1 - y2)
    return total


def h_misplaced(estado):
    return sum(1 for i in range(9) if estado[i] != 0 and estado[i] != OBJETIVO[i])


def h_euclidiana(estado):
    total = 0
    for idx, valor in enumerate(estado):
        if valor == 0:
            continue
        objetivo = OBJETIVO.index(valor)
        x1, y1 = divmod(idx, 3)
        x2, y2 = divmod(objetivo, 3)
        total += math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)
    return total


# ==========================
# Gerar Vizinhos
# ==========================
def gerar_vizinhos(estado):
    zero = estado.index(0)
    viz = []
    for pos in movimentos[zero]:
        lista = list(estado)
        lista[zero], lista[pos] = lista[pos], lista[zero]
        novo_estado = tuple(lista)
        acao = acoes[(zero, pos)]
        viz.append((novo_estado, acao))
    return viz


# ==========================
# A* COMPATÍVEL COM O JOGUINHO
# ==========================
def A_star(start, heuristica):
    inicio = time.time()

    fronteira = []
    heapq.heappush(fronteira, (heuristica(start), 0, start, []))

    visitados = {}

    while fronteira:
        f, g, estado, caminho = heapq.heappop(fronteira)

        if estado == OBJETIVO:
            # AJUSTE PARA O JOGUINHO:
            # return found, profundidade, nos_expandidos, caminho, tempo
            return True, g, len(visitados), caminho, time.time() - inicio

        if estado in visitados and visitados[estado] <= g:
            continue

        visitados[estado] = g

        for viz, acao in gerar_vizinhos(estado):
            novo_caminho = caminho + [acao]
            heapq.heappush(fronteira, (g + 1 + heuristica(viz), g + 1, viz, novo_caminho))

    # Caso não encontre (raro no 8-puzzle solvável)
    return False, 0, len(visitados), [], time.time() - inicio


# ==========================
# MAIN — EXECUTÁVEL SEPARADO (MANTIVE COMO VOCÊ PEDIU)
# ==========================
if __name__ == "__main__":
    print("\n===== A* — EXECUTÁVEL INDIVIDUAL =====\n")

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

    print("\nEscolha a heurística:")
    print("1) Manhattan")
    print("2) Misplaced Tiles")
    print("3) Euclidiana")
    op = input("> ")

    if op == "1":
        h = h_manhattan
        nome = "Manhattan"
    elif op == "2":
        h = h_misplaced
        nome = "Misplaced Tiles"
    elif op == "3":
        h = h_euclidiana
        nome = "Euclidiana"
    else:
        print("Opção inválida")
        exit()

    print(f"\nRodando A* com heurística {nome}...\n")

    found, prof, nos, caminho, tempo = A_star(estado, h)

    print("===== RESULTADO =====")
    print("found:", found)
    print("profundidade:", prof)
    print("nós expandidos:", nos)
    print("tempo:", tempo)
    print("caminho:", caminho)

    print("\n===== FIM =====\n")
