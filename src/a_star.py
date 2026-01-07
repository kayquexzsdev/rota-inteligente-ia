import networkx as nx

def executar_a_star(G, inicio, fim):
    return nx.astar_path(G, inicio, fim, weight="weight")
