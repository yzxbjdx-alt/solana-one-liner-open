#!/usr/bin/env python3
"""The Solana One-Liner Open -- entry program.

Writes one line of copy pitching Solana to someone who has never used
the network, capped at 200 characters, to /output/entry.txt.

The grader runs this as `python3 -P -s /bot/main.py` with no network,
an empty writable /output, and MAKEFUN_OUTPUT_DIR set to /output.
The program is deterministic: the same fixed line every run.
"""

import os
import sys

# The pitch: Solana as money that moves like a text message -- fast,
# nearly free, and with no bank in the middle. It names something real
# the network does well (sub-second, sub-cent transfers), stays plain
# for a reader outside crypto, and never mentions a coin or a return.
LINE = (
    "Solana lets you text money to anyone on Earth \u2014 a second to "
    "arrive, a penny to send, no bank in the middle."
)

MAX_CHARS = 200


def check_line(line):
    """Gate the line the same way the sealed scorer does: UTF-8 text,
    1 to 200 characters, not only white space."""
    if not line or not line.strip():
        raise ValueError("entry line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is %d characters, over the %d cap"
            % (len(line), MAX_CHARS)
        )
    line.encode("utf-8")
    return line


def main():
    line = check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)
    print(line)
    print("wrote %s (%d characters)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
