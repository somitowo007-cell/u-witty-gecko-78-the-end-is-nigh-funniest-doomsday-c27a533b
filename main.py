"""The End Is Nigh entry: one line predicting the day the world ends.

The program writes a single line (a doomsday date plus a funny reason)
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, no network, deterministic.
"""

import os
from pathlib import Path

LINE = "The world ends on Monday, 3 March 2031, when the last engineer who understands the legacy system finally retires."


def main():
    # One line: a date for the end, and the reason it ends that day.
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
