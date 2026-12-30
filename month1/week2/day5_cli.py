import argparse
import logging
from pathlib import Path
from week2_utils import load_summary, group_summary, plot_length_gc


def main():
    parser = argparse.ArgumentParser(description="Week 2 pipeline: summary -> group -> plot")
    parser.add_argument("--input", "-i", default="../week1/summary.csv")
    parser.add_argument("--outdir", "-o", default=".")
    parser.add_argument("--verbose", "-v", action="store_true")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    df = load_summary(args.input)
    logging.info("Loaded %d rows", len(df))

    grouped = group_summary(df)
    grouped_path = outdir / "grouped_summary.csv"
    grouped.to_csv(grouped_path, index=False)
    logging.info("Saved %s", grouped_path)

    fig_path = plot_length_gc(df, outdir / "length_gc_publication.png")
    logging.info("Saved %s", fig_path)


if __name__ == "__main__":
    main()