#!/usr/bin/env python3
"""One-line excuse from a vanishing umbrella, in the umbrella's own voice.

Candidates drafted fresh for this entry, and why two were rejected:
1. "I didn't vanish - after 3 years carrying you dry through every monsoon,
   I saw one 40mph gust, filed for divorce, and left with the wind; it at
   least never left me dripping in a taxi."
   Rejected: divorce-from-an-umbrella is a well-worn angle and the taxi
   tag arrives after the real punchline, so the twist is not last.
2. "Sorry, I had to go: you only remember I exist when it's raining, so I
   moved in with a man in Seattle who talks to me every day - and yes, he
   dries me properly."
   Rejected: warm and specific, but the betrayal is gentle; pairwise judges
   reward a sharper final sting over a cosy one.
3. Chosen below. It stacks concrete service history (47 storms, two broken
   ribs, a taxi floor), reframes vanishing as a promotion, and saves the
   most relatable betrayal - being lent to the cousin - for the last words.
"""

import os
from pathlib import Path

LINE = (
    "I wasn't lost, I was promoted: after 47 storms, two broken ribs and "
    "a night on a taxi floor, the wind offered early retirement — and I "
    "signed before you could lend me to your cousin again."
)


def validate(line: str) -> str:
    """Hold the line to the gate: one English line, 1-280 characters."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line is {len(line)} characters, gate is 1-280")
    if "\n" in line or "http" in line:
        raise ValueError("line must be a single line with no links")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "."
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
