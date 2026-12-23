#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat
on Your Shoes — entry program.

Version 3, last-night-promise cluster: a careless bedtime promise
to leave together comes due at the door; the tiny briefcase is
the label beat that makes the cat a coworker, not an obstacle.
"""

LINE = (
    "Sorry I'm late: last night I promised my cat we'd leave "
    "together, so this morning she sat on both shoes and waited "
    "for me to pack her a tiny briefcase."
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
