#!/usr/bin/env python3
"""Sorry I'm late; my cat sat on my shoes, freed the left for 3 treats, and kept the right as collateral until I agreed never to vacuum on Sundays again.

The Funniest One-Line Excuse for Being Late Because Your Cat Sat
on Your Shoes — entry program.

Version 5, champion, hostage-negotiation cluster: the left shoe is
ransomed for a specific price while the right stays as collateral
against a specific concession — the asymmetry is the mechanism, the
3 treats are load-bearing, and the Sunday-vacuuming ban is the tag.
One sentence, within the 160-character cap.
"""

LINE = (
    "Sorry I'm late; my cat sat on my shoes, freed the left for "
    "3 treats, and kept the right as collateral until I agreed "
    "never to vacuum on Sundays again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} over cap"
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as out:
        out.write(LINE + "\n")


if __name__ == "__main__":
    main()
