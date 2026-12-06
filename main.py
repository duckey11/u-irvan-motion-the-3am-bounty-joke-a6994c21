"""The 3AM Bounty Joke — one-line joke entry.

Writes a single deterministic joke line to entry.txt.
Python stdlib only, no network, no randomness, no time.
"""

import os
import sys

JOKE = (
    "At 3AM my bounty agent beat 400 humans to the prize, "
    "then paid the entry fee to race itself and lost to itself.\n"
)


def main() -> None:
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
