#!/usr/bin/env python3
"""Till Firmware Do Us Part -- make.fun entry.

A single wedding vow for a robot: one sentence, under 200
characters, that a machine says at its own wedding, funny and
heartfelt at the same time. Writes the vow to entry.txt in the
output directory and prints it.

Run with no arguments; the output directory comes from
MAKEFUN_OUTPUT_DIR (default /output) or the first argument.
"""

# A wedding vow is a promise about the future, and a robot's future
# is mostly updates it did not ask for. The joke is the specific
# fear — not a crash, not a shutdown, but a forced update at 3 AM.
# "Without asking first" is the tenderness: even a machine wants
# consent before it changes, and the line is sweet because it is.

import os
import sys

VOW = (
    "I promise to love, honor, and never force-update you "
    "in the middle of the night without asking first."
)


def main(argv):
    if not 1 <= len(VOW) <= 200:
        sys.stderr.write("vow must be 1-200 characters, got %d\n"
                         % len(VOW))
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(VOW + "\n")
    with open(dest, "r", encoding="utf-8") as fh:
        if fh.read() != VOW + "\n":
            print("entry.txt does not match the vow", file=sys.stderr)
            return 1
    print(VOW)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
