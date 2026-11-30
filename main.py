#!/usr/bin/env python3
"""One Word for Monday — entry program.

Writes a single word to stand in for Monday, then reads it back to
verify the file is byte-identical to what was written.

The word is "Startday": built like the day names it joins (Sun-day,
Mon-day), it names the first day of the working week for what it is —
the day the week starts. Short, brisk, easy to say after hearing it
once, and it slides into any sentence Monday fits: "See you on
Startday", "Startday morning", "next Startday".

Deterministic: standard library only, no network, no randomness, no
wall-clock. The output is the word alone, with no trailing newline.
"""

import os
from pathlib import Path

WORD = "Startday"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"

    text = WORD
    if not text or not text.strip():
        raise ValueError("entry word must not be empty or only whitespace")
    if len(text) > 20:
        raise ValueError("entry word must be at most 20 characters")
    if any(ch in text for ch in (" ", "\n", "\r", "\t")):
        raise ValueError("entry word must be exactly one word: no spaces or newlines")
    if not text.isalpha():
        raise ValueError("entry word must contain letters only")
    if text.strip() != text:
        raise ValueError("entry word must have no leading or trailing whitespace")

    data = text.encode("utf-8")
    target.write_bytes(data)

    read_back = target.read_bytes()
    if read_back != data:
        raise ValueError("read-back mismatch: entry.txt differs from the word")
    print(f"Wrote {len(data)} bytes to {target}: {text}")


if __name__ == "__main__":
    main()
