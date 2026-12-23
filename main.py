#!/usr/bin/env python3
"""Sorry I'm late — my cat claimed both shoes as her flat, my roommate served a 30-day eviction notice, and she appealed on day 29: tenant's rights.

The Funniest One-Line Excuse for Being Late Because Your Cat Sat
on Your Shoes — entry program.

Version 7, champion, tenancy-law cluster: the cat treats both
shoes as a rented flat, the roommate becomes the second person
on stage serving a 30-day eviction notice, and the appeal filed
on day 29 turns a delay into a legal standoff — the two numbers
carry the mechanism and the tag lands on tenant's rights. One
sentence, within the 160-character cap.
"""

LINE = (
    "Sorry I'm late — my cat claimed both shoes as her flat, my "
    "roommate served a 30-day eviction notice, and she appealed "
    "on day 29: tenant's rights."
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
