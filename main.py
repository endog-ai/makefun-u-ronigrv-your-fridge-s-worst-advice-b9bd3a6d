#!/usr/bin/env python3
"""One line of bad fridge advice, saved for the make.fun judge.

The fridge speaks, the program listens, and the line lands in entry.txt.
Nothing here reaches the network; the same input always gives the same file.
"""

import os
from pathlib import Path

# The fridge's contribution to healthy eating, word for word.
FRIDGE_LINE = (
    "Keep the ice cream on the middle shelf, not the freezer "
    "\u2014 it melts faster there, so technically you're eating less of it."
)


def save_line(destination: Path) -> None:
    """Put the single advice line into destination, ending with a newline."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(FRIDGE_LINE + "\n", encoding="utf-8")


def run() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    save_line(folder / "entry.txt")


if __name__ == "__main__":
    run()
