from Astar import A_star, h_manhattan, h_misplaced, h_euclidiana, solvavel, OBJETIVO
from BFS import BFS
from Gulosa import greedy_search
import time

def print_estado(estado):
    print((estado[0:3]))
    print((estado[3:6]))
    print((estado[6:9]))


def main():
    print("\n===== EXECUTÁVEL DO 8-PUZZLE =====\n")

    entrada = input("Digite o estado inicial em UMA linha (ex: 1 2 3 4 5 6 7 8 0):\n> ")
    lista = list(map(int, entrada.split()))
    if len(lista) != 9:
        print("❌ Erro: Digite exatamente 9 números.")
        return

    start = tuple(lista)

    print("\nEstado inicial:\n")
    print_estado(start)

    if not solvavel(start):
        print("\n⚠️  Esse estado é IMPOSSÍVEL de resolver!")
        return

    print("\n===== Algoritmos =====")
    print("1) A*")
    print("2) BFS")
    print("3) Busca Gulosa")
    escolha = input("Escolha: ")

    if escolha == "2":
        print("\nRodando BFS...\n")
        found, path, depth, nodes, tempo = BFS(start)

    else:
        print("\nHeurísticas:")
        print("1) Manhattan")
        print("2) Misplaced Tiles")
        print("3) Euclidiana")
        h = input("Escolha: ")

        if h == "1":
            heuristica = h_manhattan
            nome = "Manhattan"
        elif h == "2":
            heuristica = h_misplaced
            nome = "Misplaced Tiles"
        elif h == "3":
            heuristica = h_euclidiana
            nome = "Euclidiana"
        else:
            print("Opção inválida.")
            return

        print("\n===== RESULTADO =====\n")

        if escolha == "1":
            print(f"Rodando A* com heurística {nome}...\n")
            found, path, depth, nodes, tempo = A_star(start, heuristica)

        elif escolha == "3":
            print(f"Rodando Busca Gulosa com heurística {nome}...\n")
            found, path, depth, nodes, tempo = greedy_search(start, heuristica)

        else:
            print("Opção inválida.")
            return

    # ==========================
    # PRINT FINAL
    # ==========================
    print("\n===== RESULTADO FINAL =====")
    print("found:", found)
    print("profundidade:", depth)
    print("nós expandidos:", nodes)
    print(f"tempo: {tempo:.6f}s")
    print("caminho:", path)
    print("===== FIM =====\n")


if __name__ == "__main__":
    main()
