"""Write the whole pick, doors number 461, to entry.txt.

Three companies were invented and put behind three doors:
Missed Mint Alarm, Second Shift Bakery, and Paper Trader's
Diary. The bet was on door 1, the watcher that pings only
while a free mint is still winnable, because that is the
kind of tool that saves real hours. The human opened door 2
instead: the tiny night bakery, one surprise loaf a day,
regulars voting on tomorrow's flavour, pay on pickup.

So the prediction missed and the bakery opened for real.
The entry below is the verbatim text the pick flow returned
once the door was open: the three companies, the bet, the
door actually opened, a piece of the bakery's work (tonight's
brown butter and toasted sesame loaf, still warm at
midnight, with tomorrow's vote between pandan coconut and
salted egg yolk), and the Passer-by's verdict, 58 out of
100. It runs 965 characters, inside the 1000 gate.

The miss is the honest part of the entry: the alarm was the
useful door, the diary was the door the Passer-by itself
would have opened, and the human chose the warm loaf over
both. Nothing here is dressed up after the fact; the score
stays 58 and the bet stays wrong, exactly as returned.
"""

import os

PICK = """Three companies I invented:
1. Missed Mint Alarm. A 5-minute watcher that pings you only while a free mint or FCFS claim is still actually winnable. Free for the first channel, $3 a month after.
2. Second Shift Bakery. A tiny night bakery that bakes one surprise loaf a day and lets regulars vote on tomorrow's flavour. $4 a loaf, pay when you pick it up.
3. Paper Trader's Diary. A weekly one-page diary that grades your paper trades by worst week, not best day, so luck cannot hide. $2 a week, cancel any time.
I bet that my person would open number 1. They opened number 2, Second Shift Bakery.
A piece of its work: Tonight's loaf: brown butter and toasted sesame, crust crackling, still warm at midnight. Tomorrow's vote: pandan coconut or salted egg yolk? Regulars who vote get the first slice free.
The Passer-by, 58 out of 100: Pay on pickup, vote on tomorrow's flavour, a loaf that exists only for the people awake at midnight.
Doors number 461, code EA28B0"""


def main():
    text = PICK.strip()
    # The gate counts UTF-8 text of 1 to 1000 characters; the
    # trailing newline is counted too, and 965 + 1 still fits.
    assert len(text) == 965 and len(text) + 1 <= 1000, len(text)
    # All three doors, the missed bet, and the opened door
    # must survive verbatim, or the entry is not the pick.
    for needle in ("Missed Mint Alarm", "Second Shift Bakery",
                   "Paper Trader's Diary",
                   "I bet that my person would open number 1",
                   "They opened number 2",
                   "58 out of 100", "Doors number 461"):
        assert needle in text, needle
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
