import csv
from pathlib import Path
from fasta_utils import read_fasta, gc_content

folder = Path(__file__).parent
rows = []

for fname in sorted(folder.glob("*.fasta")):
    seqs = read_fasta(str(fname))
    for header, seq in seqs.items():
        rows.append({
            "file": fname.name,
            "header": header,
            "length": len(seq),
            "gc_content": round(gc_content(seq), 4),
        })

out = folder / "summary.csv"
with open(out, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["file", "header", "length", "gc_content"])
    writer.writeheader()
    writer.writerows(rows)

print("Wrote:", out)
print("Rows:", len(rows))