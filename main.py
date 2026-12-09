#!/usr/bin/env python3
"""Write one one-line recipe for Madam Moiselle perfume to entry.txt.

Reads OUTPUT_DIR (default "output"), creates it if needed, and writes
exactly one line to $OUTPUT_DIR/entry.txt, then exits 0. Deterministic:
the same bytes on every run. Standard library only, no network access,
no reads outside this repository.
"""

import os

LINE = (
    "Steep rose petals and jasmine in grain alcohol overnight, strain, "
    "add a whisper of vanilla and musk, then bottle it -- Madam Moiselle: "
    "elegance you can spritz."
)


def main() -> int:
    if "\n" in LINE or not 100 <= len(LINE) <= 180:
        raise ValueError("entry line must be a single line of 100-180 chars")
    output_dir = os.environ.get("OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
