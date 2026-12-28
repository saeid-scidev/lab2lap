from fasta_utils import read_fasta, summarize, gc_content
import os

folder = "."  # run from inside month1/week1/
fasta_files = sorted(f for f in os.listdir(folder) if f.endswith(".fasta"))

for fname in fasta_files:
    print(f"\n>>> {fname}")
    seqs = read_fasta(fname)
    summarize(seqs)