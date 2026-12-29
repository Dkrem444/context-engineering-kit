#!/usr/bin/env python3
"""Count tokens in text files, to compare context sizes.

Uses the tiktoken tokenizer (o200k_base) if it is installed.
Otherwise estimates tokens as characters divided by 4.

Usage:
    python3 tools/count_tokens.py baseline/ALL-CONTEXT.md kit/*.md
"""

import sys
from pathlib import Path

try:
    import tiktoken

    ENCODING = tiktoken.get_encoding("o200k_base")
except Exception:  # tiktoken missing or its data could not be loaded
    ENCODING = None


def count(text):
    if ENCODING is not None:
        return len(ENCODING.encode(text))
    return round(len(text) / 4)


def main(paths):
    if not paths:
        print(__doc__)
        return 1

    if ENCODING is not None:
        print("Method: tiktoken o200k_base (close estimate for other models)")
    else:
        print("Method: ESTIMATE, characters / 4 (install tiktoken for a better count)")

    totals = {}
    print(f"{'tokens':>8}  file")
    for p in paths:
        path = Path(p)
        n = count(path.read_text(encoding="utf-8"))
        print(f"{n:>8}  {path}")
        folder = path.parent.name or "."
        totals[folder] = totals.get(folder, 0) + n

    if len(paths) > 1:
        print()
        for folder, n in totals.items():
            print(f"{n:>8}  total for folder: {folder}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
