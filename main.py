"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes a single one-liner (<= 25 English words) to /output/entry.txt.
"""

import os

ENTRY = (
    "Grandma, I teach computers to guess what people want, "
    "and somehow that pays better than farming."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
