#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry: LaundryLint.

Writes exactly one sentence (at most 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only,
fully deterministic.
"""

import os

ENTRY = (
    "LaundryLint is backed by the lint trap: every load mints a little more, "
    "nobody knows what it is made of, and holders have been saving it for years."
)


def main():
    # Gate: entry.txt must be UTF-8 text of 1 to 160 characters.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
