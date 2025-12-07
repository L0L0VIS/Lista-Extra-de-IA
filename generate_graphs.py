import pandas as pd
import matplotlib.pyplot as plt
import os

# ==============================
# Configurações
# ==============================

CSV_FILE = "resultados.csv"
OUTPUT_DIR = "graphs"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ==============================
# Carregar CSV
# ==============================

df = pd.read_csv(CSV_FILE)

# Normalizar colunas
df.columns = [c.strip().lower() for c in df.columns]

# Renomear para padrão interno
df.rename(columns={
    "estado_inicial": "start_state",
    "algoritmo": "algorithm",
    "heuristica": "heuristic",
    "tempo": "time",
    "nos": "visited",
    "profundidade": "depth"
}, inplace=True)

# Converter numéricos
df["time"] = pd.to_numeric(df["time"], errors="coerce")
df["visited"] = pd.to_numeric(df["visited"], errors="coerce")
df["depth"] = pd.to_numeric(df["depth"], errors="coerce")

# Remover entradas não executadas (tempo = 0 nos casos impossíveis)
df_valid = df[df["time"] > 0]

# ==============================
# PLOT 1 – Tempo por Algoritmo
# ==============================

plt.figure(figsize=(10,6))
df_valid.groupby("algorithm")["time"].mean().plot(kind="bar")
plt.ylabel("Tempo médio (s)")
plt.title("Tempo Médio por Algoritmo")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/tempo_por_algoritmo.png")
plt.close()

# ==============================
# PLOT 2 – Nós visitados por Algoritmo
# ==============================

plt.figure(figsize=(10,6))
df_valid.groupby("algorithm")["visited"].mean().plot(kind="bar")
plt.ylabel("Nós Visitados (média)")
plt.title("Nós Visitados por Algoritmo")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/visitados_por_algoritmo.png")
plt.close()

# ==============================
# PLOT 3 – Profundidade média por Algoritmo
# ==============================

plt.figure(figsize=(10,6))
df_valid.groupby("algorithm")["depth"].mean().plot(kind="bar")
plt.ylabel("Profundidade (média)")
plt.title("Profundidade por Algoritmo")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/profundidade_por_algoritmo.png")
plt.close()

# ==============================
# PLOT 4 – Comparação de heurísticas do A*
# ==============================

a_star = df_valid[df_valid["algorithm"] == "A*"]

if not a_star.empty:

    # Tempo
    plt.figure(figsize=(10,6))
    a_star.groupby("heuristic")["time"].mean().plot(kind="bar")
    plt.ylabel("Tempo médio (s)")
    plt.title("A* – Tempo por Heurística")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/a_star_tempo_heuristicas.png")
    plt.close()

    # Visitados
    plt.figure(figsize=(10,6))
    a_star.groupby("heuristic")["visited"].mean().plot(kind="bar")
    plt.ylabel("Nós Visitados (média)")
    plt.title("A* – Nós Visitados por Heurística")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/a_star_visitados_heuristicas.png")
    plt.close()

    # Profundidade
    plt.figure(figsize=(10,6))
    a_star.groupby("heuristic")["depth"].mean().plot(kind="bar")
    plt.ylabel("Profundidade (média)")
    plt.title("A* – Profundidade por Heurística")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/a_star_profundidade_heuristicas.png")
    plt.close()

# ==============================
# PLOT 5 – Tempo por estado inicial
# ==============================

plt.figure(figsize=(12,6))
df_valid.groupby("start_state")["time"].mean().plot(kind="bar")
plt.ylabel("Tempo médio (s)")
plt.title("Tempo Médio por Estado Inicial")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/tempo_por_estado_inicial.png")
plt.close()

# ==============================
# PLOT 6 – Visitados por estado inicial
# ==============================

plt.figure(figsize=(12,6))
df_valid.groupby("start_state")["visited"].mean().plot(kind="bar")
plt.ylabel("Nós Visitados (média)")
plt.title("Nós Visitados por Estado Inicial")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/visitados_por_estado_inicial.png")
plt.close()

print("\n✅ GRÁFICOS GERADOS COM SUCESSO EM:", OUTPUT_DIR)
