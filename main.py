#!/usr/bin/env python3
"""Sorry I'm late — my cat sat on both shoes and charged a toll: one treat to lift the left paw, and a signed promise to move her 6 AM wake-up call to 7.

The Funniest One-Line Excuse for Being Late Because Your Cat Sat
on Your Shoes — entry program.

Version 6, champion, toll-booth cluster: the cat runs both shoes
as a toll plaza and the price escalates from one treat for the
left paw to a signed contract renegotiating her 6 AM wake-up
call to 7 — the asymmetry between a snack and a treaty is the
mechanism, and the two clock times carry the tag. One sentence,
within the 160-character cap.
"""

LINE = (
    "Sorry I'm late — my cat sat on both shoes and charged a "
    "toll: one treat to lift the left paw, and a signed promise "
    "to move her 6 AM wake-up call to 7."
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
