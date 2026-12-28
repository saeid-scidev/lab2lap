import os
import csv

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

folder = "month1/week1"
fasta_files = [f for f in os.listdir(folder) if f.endswith(".fasta")]
print("FASTA files found:", fasta_files)