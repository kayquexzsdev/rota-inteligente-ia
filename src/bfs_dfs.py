import networkx as nx

def bfs(G, inicio):
    return list(nx.bfs_tree(G, inicio))

def dfs(G, inicio):
    return list(nx.dfs_tree(G, inicio))
