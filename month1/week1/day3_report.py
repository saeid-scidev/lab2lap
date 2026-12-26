

genes = ["SIRT1", "FOXO3", "TP53", "mTOR", "AMPK"]

for i, gene in enumerate(genes, start=1):
    print(f"{i}. {gene}")

genes = ["SIRT1", "FOXO3", "TP53"]
lengths = [4107, 3200, 2512]

for gene, length in zip(genes, lengths):
    print(f"{gene}: {length} nt")

# continue: skip a specific element
for gene in genes:
    if gene == "TP53":
        continue
    print("Processing:", gene)

# break: stop the loop entirely
for gene in genes:
    if gene == "TP53":
        print("Stopping at:", gene)
        break
    print("Processing:", gene)


def read_fasta(path):
    sequences = {}
    header = None
    seq_lines = []

    try:
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                if line.startswith(">"):
                    if header is not None:
                        sequences[header] = "".join(seq_lines)
                    header = line[1:]
                    seq_lines = []
                else:
                    seq_lines.append(line)
            if header is not None:
                sequences[header] = "".join(seq_lines)
    except FileNotFoundError:
        print(f"Error: file not found → {path}")
        return {}
    return sequences


def gc_content(seq):
    seq = seq.upper()
    gc = seq.count("G") + seq.count("C")
    return gc / len(seq) if len(seq) > 0 else 0.0


def summarize(seqs):
    """Print a clean summary table for all sequences."""
    print("=" * 80)
    print(f"{'#':>3}  {'Header':<50} {'Length':>8} {'GC%':>7}")
    print("-" * 80)
    for i, (header, seq) in enumerate(seqs.items(), start=1):
        short_header = header[:50]
        print(f"{i:>3}  {short_header:<50} {len(seq):>8} {gc_content(seq):>6.2%}")
    print("=" * 80)


seqs = read_fasta("month1/week1/example.fasta")
summarize(seqs)

