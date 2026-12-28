"""FASTA utilities for lab2lap — Month 1, Week 1."""

import logging

logger = logging.getLogger(__name__)

def read_fasta(path):
    """Read a FASTA file and return {header: sequence}."""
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
        logger.error("File not found: %s", path)
        return {}
    except PermissionError:
        logger.error("Permission denied: %s", path)
        return {}
    except Exception as e:
        logger.exception("Unexpected error while reading %s: %s", path, e)
        return {}

    if not sequences:
        logger.warning("No sequences found in %s", path)
    return sequences

def setup_logging(level=logging.INFO):
    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

def gc_content(seq):
    """Return GC fraction (0–1)."""
    seq = seq.upper()
    gc = seq.count("G") + seq.count("C")
    return gc / len(seq) if len(seq) > 0 else 0.0


def summarize(seqs):
    """Print a summary table for a dict of sequences."""
    print("=" * 80)
    print(f"{'#':>3}  {'Header':<50} {'Length':>8} {'GC%':>7}")
    print("-" * 80)
    for i, (header, seq) in enumerate(seqs.items(), start=1):
        print(f"{i:>3}  {header[:50]:<50} {len(seq):>8} {gc_content(seq):>6.2%}")
    print("=" * 80)

if __name__ == "__main__":
    import os
    folder = "."
    fasta_files = sorted(f for f in os.listdir(folder) if f.endswith(".fasta"))
    for fname in fasta_files:
        print(f"\n>>> {fname}")
        seqs = read_fasta(fname)
        summarize(seqs)