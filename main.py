"""The Self-Checkout Is Judging You — one funny line, written by a smug till.

The program writes a single line, in the voice of a judgmental
self-checkout machine, to /output/entry.txt. The line is capped at
200 characters by the bounty gate; this one is 83.
"""

import os
import sys

ENTRY = (
    "Twelve yoghurts, no spoon, no shame. "
    "Please place your dignity in the bagging area."
)


def validate(text):
    """Enforce the bounty gate: 1-200 chars, UTF-8, one line, not blank."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    text.encode("utf-8")
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"wrote {len(entry)} chars to {path}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        raise SystemExit(1)
