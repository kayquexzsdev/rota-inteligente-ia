import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

def executar_kmeans():
    df = pd.read_csv("data/entregas.csv")

    kmeans = KMeans(n_clusters=2, random_state=0)
    df["cluster"] = kmeans.fit_predict(df[["x", "y"]])

    plt.scatter(df["x"], df["y"], c=df["cluster"])
    plt.title("Agrupamento de Entregas (K-Means)")
    plt.savefig("outputs/clusters.png")
    plt.close()
