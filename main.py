"""Write the fridge's worst advice to entry.txt.

Reads the output directory from MAKEFUN_OUTPUT_DIR (falling back to
OUTPUT_DIR, then /output) and writes a single one-sentence entry as
UTF-8 text to entry.txt inside it.
"""

import os

ENTRY = (
    "I hid the salad behind the cake so you'd find the cake first "
    "\u2014 I'm not ruining your diet, I'm prioritising your happiness."
)


def main():
    # Gate: one sentence, 1-280 chars, UTF-8.
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside the 1-280 gate")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
