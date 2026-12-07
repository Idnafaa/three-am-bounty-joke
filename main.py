#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy about AI agents hunting bounties at 3am
to /output/entry.txt. The entry is a single 96-character line with no
trailing newline and no explanation: the scorer reads the file bytes
as-is, so the text, the length, and the missing newline are all part
of the entry.
"""

import os

# The entry: one self-contained joke line, exactly 96 characters.
# Kept as a single module-level constant so the submitted text lives in
# exactly one place and cannot drift between a draft and the output.
LINE = "At 3am, my agent filed a bug report against me: 'Human keeps sleeping during peak bounty hours.'"


def write_entry(path: str = "/output/entry.txt") -> None:
    """Write the joke line to *path*.

    Exactly one line, no trailing newline: the scorer counts bytes, so
    even a single extra ``\\n`` would change the entry.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
