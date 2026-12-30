import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../week1/summary.csv")
df["gene"] = df["file"].str.replace(".fasta", "", regex=False).str.upper()

fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

# Panel A — sequence length
axes[0].bar(df["gene"], df["length"], color="steelblue", edgecolor="black")
axes[0].set_title("Sequence length per gene", fontsize=12)
axes[0].set_ylabel("Length (nt)", fontsize=11)
axes[0].set_xlabel("Gene", fontsize=11)
for i, v in enumerate(df["length"]):
    axes[0].text(i, v + 50, str(v), ha="center", fontsize=9)
axes[0].spines["top"].set_visible(False)
axes[0].spines["right"].set_visible(False)

# Panel B — GC content
axes[1].bar(df["gene"], df["gc_content"], color="seagreen", edgecolor="black")
axes[1].set_title("GC content per gene", fontsize=12)
axes[1].set_ylabel("GC fraction", fontsize=11)
axes[1].set_xlabel("Gene", fontsize=11)
axes[1].set_ylim(0, 1)
for i, v in enumerate(df["gc_content"]):
    axes[1].text(i, v + 0.02, f"{v:.2%}", ha="center", fontsize=9)
axes[1].spines["top"].set_visible(False)
axes[1].spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("length_gc_publication.png", dpi=300, bbox_inches="tight")
plt.show()
print("Saved length_gc_publication.png")