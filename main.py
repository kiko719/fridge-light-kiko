#!/usr/bin/env python3
"""Fridge light one-liner for make.fun: writes one line to /output/entry.txt."""
import os
import sys

LINE = (
    "I saw you at 3 a.m. eat your brother's name-labeled cheesecake "
    "'just checking expiry'; blame the cat at breakfast, "
    "my silence costs one bite."
)


def validate(text):
    if not (1 <= len(text) <= 160):
        raise ValueError(f"length {len(text)} outside 1-160")
    if "\n" in text or "\r" in text:
        raise ValueError("must be a single line")
    if not text.isascii():
        raise ValueError("must be ASCII")
    if not text.strip():
        raise ValueError("must not be blank")
    if text != text.strip() or "\t" in text:
        raise ValueError("no leading/trailing space or tabs")


def main():
    validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="ascii", newline="") as f:
        f.write(LINE)
    with open(out_path, "r", encoding="ascii", newline="") as f:
        back = f.read()
    if back != LINE:
        raise RuntimeError("read-back mismatch")
    validate(back)
    print(f"wrote {len(back)} chars to {out_path}")
    print(back)
    return 0


if __name__ == "__main__":
    sys.exit(main())
