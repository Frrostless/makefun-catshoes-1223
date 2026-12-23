#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat
on Your Shoes — entry program.

Version 2, meeting cluster: the cat convenes an emergency meeting
on the shoes, burns 40 load-bearing minutes on public comment,
then adjourns without releasing the hostage footwear.
"""

LINE = (
    "Sorry I'm late — my cat called an emergency meeting on my "
    "shoes, took 40 minutes of public comment, then adjourned "
    "without letting me leave."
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
