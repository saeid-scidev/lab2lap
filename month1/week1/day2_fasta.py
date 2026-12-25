# Day 2 — FASTA parsing
# A FASTA file has records like:
# >header line
# SEQUENCE
# SEQUENCE (continued)
# >next header
# ...

def read_fasta(path):
    """Read a FASTA file and return a dict: {header: sequence}."""
    sequences = {}
    header = None
    seq_lines = []

    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                # save previous record
                if header is not None:
                    sequences[header] = "".join(seq_lines)
                header = line[1:]  # drop the '>'
                seq_lines = []
            else:
                seq_lines.append(line)
        # save the last record
        if header is not None:
            sequences[header] = "".join(seq_lines)

    return sequences

seqs = read_fasta("month1/week1/example.fasta")
print("Number of sequences:", len(seqs))
for header, seq in seqs.items():
    print(header[:60], "| length:", len(seq))

def sequence_length(seq):
    return len(seq)

def gc_content(seq):
    """Return GC fraction (0–1). Works for DNA and RNA."""
    seq = seq.upper()
    gc = seq.count("G") + seq.count("C")
    return gc / len(seq) if len(seq) > 0 else 0.0

for header, seq in seqs.items():
    print(f"{header[:50]:50s} len={sequence_length(seq):5d} GC={gc_content(seq):.2%}")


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
    except Exception as e:
        print(f"Unexpected error: {e}")
        return {}

    return sequences


seqs = read_fasta("month1/week1/example.fasta")
for header, seq in seqs.items():
    total = (
        seq.upper().count("A")
        + seq.upper().count("T")
        + seq.upper().count("G")
        + seq.upper().count("C")
    )
    print("Length:", len(seq))
    print("A+T+G+C:", total)
    print("Match:", total == len(seq))

seqs = read_fasta("month1/week1/does_not_exist.fasta")
print("Returned:", seqs)