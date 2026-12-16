"""Write the funniest one-line text a cat would send its human at 3 A.M.

The joke: every cat owner knows the 3 A.M. stare into an empty corner.
The cat is not asking for food or a door -- it is annoyed that the human's
snoring is disturbing whatever it has been watching, and the last beat
turns the threat around on the human.
"""

import os
from pathlib import Path

LINE = (
    "stop snoring. you're scaring the thing in the corner "
    "i've been staring at for 40 minutes. now it's looking at you"
)

# Sealed gate: one line of 1-120 characters, not only whitespace.
assert 1 <= len(LINE) <= 120 and "\n" not in LINE and LINE.strip()


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
