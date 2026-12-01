#!/usr/bin/env python3
"""The Useless Invention Pitch Tank entry.

Writes one line (200 characters or fewer) selling a completely useless
everyday invention to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to "."
only when the variable is unset). No trailing newline: the 200-character
cap counts every byte.
"""

import os

PITCH = (
    "I'm asking $200,000 for the Sharpener Pro: it sharpens your "
    "pencil so perfectly it becomes a toothpick, then charges you extra "
    "for the toothpick."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
