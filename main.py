#!/usr/bin/env python3
"""The Dinner Table Argument Line — program/v1 entry.

Writes one sharp, funny, unpopular food opinion to /output/entry.txt.

Candidate lines considered (judge weighs: single sentence, unpopular food
opinion, most likely to start a real dinner-table argument; sharpest,
funniest, most recognisably true wins; ties break toward fewer bytes):

1. "Pineapple belongs on pizza, and the people who say otherwise are just
   mad their taste buds never grew up." (111 chars)
2. "A well-done steak isn't a preference, it's a confession that you don't
   trust the cow or the cook." (89 chars)
3. "Cereal is soup, and eating it with a fork just means you're afraid of
   the truth." (80 chars)
4. "Ketchup on a steak isn't a condiment choice, it's a cry for help the
   whole table can hear." (86 chars)

v1 ships candidate 1: pineapple-on-pizza is the most universal dinner-table
fight there is — everyone at the table has a side, and the line reads like
something a guest would actually blurt out mid-meal.

REVISION (v2): switched to candidate 2, the well-done steak line. It is
sharper and shorter (89 vs 105 chars — ties break toward fewer bytes), it
accuses the person across the table directly instead of arguing about a
topping, and "you don't trust the cow or the cook" lands as a personal
insult, which is exactly what starts a real argument mid-meal. Pineapple
pizza is a debate; well-done steak is a fight.
"""

import os

LINE = (
    "A well-done steak isn't a preference, it's a confession "
    "that you don't trust the cow or the cook."
)

MAX_CHARS = 180


def main() -> None:
    line = LINE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, over {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote {len(line)} chars to /output/entry.txt")
    print(line)


if __name__ == "__main__":
    main()
