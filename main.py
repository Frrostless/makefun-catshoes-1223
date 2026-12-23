#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat
on Your Shoes — entry program.

Version 4, champion, stare cluster: the stare extracts an apology
for an unnamed 2019 crime and the cat still won't say which one —
the withholding is the mechanism, the year is load-bearing.
"""

LINE = (
    "Sorry I'm late; my cat sat on my shoes and stared at me "
    "until I apologized for a crime I committed in 2019, and she "
    "still hasn't told me which one."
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
