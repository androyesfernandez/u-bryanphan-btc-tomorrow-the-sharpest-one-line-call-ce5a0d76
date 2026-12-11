"""Deterministic entry writer for the BTC tomorrow one-line call.

Writes the single-sentence forecast exactly as specified, followed by
one newline, to /output/entry.txt on every run.
"""

import os

ENTRY_TEXT = "BTC/USD closes 12 Dec 2026 at $46,200, down as November CPI at 3.7% y/y drives a sweep of $46,000 liquidity."
OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, OUTPUT_FILENAME)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
