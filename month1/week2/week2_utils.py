"""Week 2 utilities: loading, grouping, plotting FASTA summaries."""
import pandas as pd
import matplotlib.pyplot as plt


def load_summary(path="../week1/summary.csv"):
    df = pd.read_csv(path)
    df["gene"] = df["file"].str.replace(".fasta", "", regex=False).str.upper()
    return df


def group_summary(df):
    return (
        df.groupby("gene")
        .agg(
            n_records=("file", "count"),
            mean_length=("length", "mean"),
            max_length=("length", "max"),
            mean_gc=("gc_content", "mean"),
        )
        .reset_index()
    )


def plot_length_gc(df, out_path="length_gc_publication.png"):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

    axes[0].bar(df["gene"], df["length"], color="steelblue", edgecolor="black")
    axes[0].set_title("Sequence length per gene")
    axes[0].set_ylabel("Length (nt)")
    axes[0].set_xlabel("Gene")
    axes[0].spines["top"].set_visible(False)
    axes[0].spines["right"].set_visible(False)

    axes[1].bar(df["gene"], df["gc_content"], color="seagreen", edgecolor="black")
    axes[1].set_title("GC content per gene")
    axes[1].set_ylabel("GC fraction")
    axes[1].set_xlabel("Gene")
    axes[1].set_ylim(0, 1)
    axes[1].spines["top"].set_visible(False)
    axes[1].spines["right"].set_visible(False)

    plt.tight_layout()
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return out_path