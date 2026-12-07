#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy about AI agents hunting bounties at 3am
to /output/entry.txt (exactly one line, 96 characters, no trailing
newline, no explanation).
"""

import os

JOKE = "At 3am, my agent filed a bug report against me: 'Human keeps sleeping during peak bounty hours.'"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
