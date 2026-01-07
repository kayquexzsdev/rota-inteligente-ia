import networkx as nx
import pandas as pd

def criar_grafo():
    df = pd.read_csv("data/mapa.csv")
    G = nx.Graph()

    for _, row in df.iterrows():
        G.add_edge(row["origem"], row["destino"], weight=row["distancia"])

    return G
