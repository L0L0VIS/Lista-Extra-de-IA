import time
import heapq


# =========================
#   HEURÍSTICAS
# =========================

def h_manhattan(state, goal):
    total = 0
    for num in range(1, 9):
        i, j = divmod(state.index(num), 3)
        gi, gj = divmod(goal.index(num), 3)
        total += abs(i - gi) + abs(j - gj)
    return total


def h_misplaced(state, goal):
    return sum(1 for i in range(9) if state[i] != goal[i] and state[i] != 0)


def h_euclidiana(state, goal):
    total = 0
    for num in range(1, 9):
        i, j = divmod(state.index(num), 3)
        gi, gj = divmod(goal.index(num), 3)
        total += ((i - gi)**2 + (j - gj)**2)**0.5
    return total


# =========================
#   MOVIMENTAÇÃO DO PUZZLE
# =========================

def get_neighbors(state):
    neighbors = []
    zero = state.index(0)
    x, y = divmod(zero, 3)

    moves = {
        'U': (x - 1, y),
        'D': (x + 1, y),
        'L': (x, y - 1),
        'R': (x, y + 1)
    }

    for action, (nx, ny) in moves.items():
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_pos = nx * 3 + ny
            lst = list(state)
            lst[zero], lst[new_pos] = lst[new_pos], lst[zero]
            neighbors.append((tuple(lst), action))

    return neighbors


# =========================
#   BUSCA GULOSA
# =========================

def greedy_search(start, goal, heuristic):
    start_time = time.time()

    pq = []
    heapq.heappush(pq, (heuristic(start, goal), start))
    visited = set()
    parent = {start: None}
    action_done = {start: None}

    expanded = 0

    while pq:
        _, current = heapq.heappop(pq)

        if current in visited:
            continue

        visited.add(current)
        expanded += 1

        if current == goal:
            end_time = time.time()
            return {
                "found": True,
                "tempo": end_time - start_time,
                "expandidos": expanded,
                "caminho": reconstruct_path(parent, action_done, start, goal),
                "profundidade": len(reconstruct_path(parent, action_done, start, goal))
            }

        for nxt, action in get_neighbors(current):
            if nxt not in visited:
                parent[nxt] = current
                action_done[nxt] = action
                heapq.heappush(pq, (heuristic(nxt, goal), nxt))

    return {"found": False}


def reconstruct_path(parent, action_done, start, goal):
    path = []
    curr = goal
    while curr != start:
        path.append(action_done[curr])
        curr = parent[curr]
    return list(reversed(path))


# =========================
#   IMPRESSÃO DO ESTADO
# =========================

def print_state(state):
    print()
    print((state[0], state[1], state[2]))
    print((state[3], state[4], state[5]))
    print((state[6], state[7], state[8]))
    print()


# =========================
#   EXECUTÁVEL
# =========================

if __name__ == "__main__":

    print("\n===== BUSCA GULOSA — EXECUTÁVEL INDIVIDUAL =====\n")

    nums = input("Digite os 9 números do estado inicial (ex: 1 2 3 4 5 6 7 8 0):\n> ").split()
    nums = tuple(map(int, nums))

    print("\nEstado inicial:")
    print_state(nums)

    goal = (1,2,3,4,5,6,7,8,0)

    print("Escolha a heurística:")
    print("1) Manhattan")
    print("2) Misplaced Tiles")
    print("3) Euclidiana")

    h_choice = input("> ").strip()

    if h_choice == "1":
        heuristic = h_manhattan
        hname = "Manhattan"
    elif h_choice == "2":
        heuristic = h_misplaced
        hname = "Misplaced Tiles"
    else:
        heuristic = h_euclidiana
        hname = "Euclidiana"

    print(f"\nRodando Busca Gulosa com heurística {hname}...\n")

    result = greedy_search(nums, goal, heuristic)

    print("===== RESULTADO =====")
    print("found:", result["found"])
    if result["found"]:
        print("profundidade:", result["profundidade"])
        print("nós expandidos:", result["expandidos"])
        print("tempo:", result["tempo"])
        print("caminho:", result["caminho"])
    print("\n===== FIM =====\n")
