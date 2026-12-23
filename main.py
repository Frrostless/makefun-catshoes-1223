#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat
on Your Shoes — entry program.

Version 1, warm-shoes service cluster: the cat preheats both shoes
to a load-bearing 98 degrees and withholds them until the service
gets a five-star rating; the boss is put on stage as the person
being apologized to.
"""

LINE = (
    "Sorry I'm late — my cat preheated both shoes to a perfect "
    "98 degrees and refused to release them until I'd rated the "
    "service five stars."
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
