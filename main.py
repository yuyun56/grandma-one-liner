"""Grandma's Funniest One-Liner.

Writes a single line of at most 120 characters to /output/entry.txt.
Falls back to ./entry.txt locally. Deterministic, no network.
"""

import os

LINE = (
    "Sweetheart, I put my glasses on to find my glasses — so if this "
    "comes twice, I'm waving with both hands. Love, Grandma"
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
