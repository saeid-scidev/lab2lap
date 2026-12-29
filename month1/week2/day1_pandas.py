import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../week1/summary.csv")
print(df.head())
print(df.info())
print(df.describe())
print(df.columns.tolist())



fig, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].bar(df["file"], df["length"], color="steelblue")
axes[0].set_title("Sequence length")
axes[0].set_ylabel("nt")

axes[1].bar(df["file"], df["gc_content"], color="seagreen")
axes[1].set_title("GC content")
axes[1].set_ylabel("fraction")

plt.tight_layout()
plt.savefig("length_gc.png", dpi=150)
plt.show()