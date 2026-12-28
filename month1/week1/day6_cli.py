import argparse
import logging
import os
from fasta_utils import read_fasta, summarize, setup_logging


def main():
    parser = argparse.ArgumentParser(
        description="Summarize FASTA files in a folder."
    )
    parser.add_argument("--input", "-i", default=".", help="Folder containing .fasta files")
    parser.add_argument("--verbose", "-v", action="store_true", help="Enable verbose logging")
    args = parser.parse_args()

    setup_logging(logging.DEBUG if args.verbose else logging.INFO)

    if not os.path.isdir(args.input):
        logging.error("Input folder does not exist: %s", args.input)
        return

    files = sorted(f for f in os.listdir(args.input) if f.endswith(".fasta"))
    if not files:
        logging.warning("No .fasta files found in %s", args.input)
        return

    for fname in files:
        print(f"\n>>> {fname}")
        seqs = read_fasta(os.path.join(args.input, fname))
        summarize(seqs)


if __name__ == "__main__":
    main()