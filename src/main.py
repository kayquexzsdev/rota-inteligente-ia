from graph import criar_grafo
from a_star import executar_a_star
from bfs_dfs import bfs, dfs
from clustering import executar_kmeans
import networkx as nx
import matplotlib.pyplot as plt

G = criar_grafo()

rota = executar_a_star(G, "Centro", "D")
print("Melhor rota com A*:", rota)

print("BFS:", bfs(G, "Centro"))
print("DFS:", dfs(G, "Centro"))

pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True)
labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.savefig("outputs/grafo.png")
plt.close()

# 🔒 Proteção para o clustering não quebrar o programa
try:
    executar_kmeans()
except Exception as e:
    print("Clustering não executado:", e)
