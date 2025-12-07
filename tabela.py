import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

CSV_FILE = "resultados.csv"
OUTPUT = "graficos/tabela.png"

# Criar pasta se não existir
os.makedirs("graficos", exist_ok=True)

# Carregar CSV
df = pd.read_csv(CSV_FILE)

# Ajustar tamanho da figura dinamicamente
fig, ax = plt.subplots(figsize=(16, 7))
ax.axis('off')

# Cores
header_color = (0.2, 0.4, 0.7)   # azul escuro
row_colors = [(0.95, 0.95, 0.95), (1, 1, 1)]  # alternadas

# Criar tabela
table = ax.table(
    cellText=df.values,
    colLabels=df.columns,
    loc='center',
    cellLoc='center'
)

# Estilo do cabeçalho
for col_index, col_name in enumerate(df.columns):
    cell = table[0, col_index]
    cell.set_facecolor(header_color)
    cell.set_text_props(color='white', weight='bold')

# Estilo das linhas alternadas
for i in range(1, len(df) + 1):
    color = row_colors[i % 2]
    for j in range(len(df.columns)):
        table[i, j].set_facecolor(color)

# Ajustes de fonte e escala
table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1, 1.3)

# Salvar imagem
plt.savefig(OUTPUT, dpi=300, bbox_inches='tight')
plt.close()

print("Tabela colorida gerada em:", OUTPUT)
