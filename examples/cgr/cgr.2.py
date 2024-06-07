import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


with open("NC_001802.1.k4.cgr") as cgr:
    data = list(map(eval, cgr.read().split()))
    df = pd.DataFrame(data, columns=["X", "Y", "Alpha"])

    # Take the ceiling of X and Y values
    df["X"] = np.floor(df["X"]).astype(int)
    df["Y"] = np.floor(df["Y"]).astype(int)

    heatmap_data = df.pivot(columns=["Y"], index=["X"], values="Alpha").fillna(0)

    plt.figure(figsize=(10, 10))
    plt.title("NC_001802 CGR 4-mer Plot")
    sns.heatmap(heatmap_data, cmap="grey")
    plt.savefig("NC_001802.1.k4.cgr.png", dpi=150)
    plt.show()
