#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

The brief: one comedic line, 1-140 characters, spoken in the voice of a
WiFi router explaining why it dropped the connection at exactly the wrong
moment. No code, no links, just the line. The program writes that line to
/output/entry.txt.

How the line was picked (two passes, done by hand in this session):

Pass 1 — thirteen original candidates, each scored 0-10 on the judge's own
five criteria, in order: (1) it is the router's excuse for dropping the
connection at the worst possible moment, (2) a real turn or misdirection,
(3) the router sounds like a person with a personality and a flimsy excuse,
(4) freshness, (5) it lands for a general reader with no setup.

Pass 2 — revision of the leading draft. The revenge draft ("You unplugged
me in 2019...") led pass 1, but its first ending only gestured at payback.
The revision aims the grudge at the worst moment instead: the router did
not just wait, it waited for the owner's biggest call, and struck then.
Deliberately no year-count claim (no "waited six years" / "seven years"):
2019 to now is arithmetic a reader could catch out, and the line is
stronger without it. The wait itself, plus "this was it" closing it, is
the turn: the drop was not an accident, it was a seven-year plan executed
on the one call that mattered.

Scores (subject / twist / voice / fresh / lands, each 0-10):

    winner  "You unplugged me in 2019. I waited for your biggest call —
             this was it."                                     9/9/9/9/8 = 44
    "You paid for gigabit. I delivered a grudge, free of charge."
                                                                8/8/8/7/8 = 39
    "Your call was important. That's exactly why I chose it."
                                                                9/8/8/6/7 = 38
    "I heard every word of that call. I just decided you didn't
     need the ending."                                          8/8/8/7/7 = 38
    "I dropped the call the way you dropped me behind the sofa
     in 2019."                                                  9/7/8/7/7 = 38
    "You call it an outage. I call it annual leave, taken all
     at once."                                                  8/8/8/7/7 = 38
    "I've been blinking green for years. Tonight I blinked red —
     on purpose."                                               8/7/8/7/7 = 37
    "My lights were on. My patience was off. Guess which one
     mattered."                                                 8/8/8/6/7 = 37
    "I didn't drop you. I just finally got my turn to talk, and
     you weren't listening."                                    8/7/8/7/7 = 37
    "I took it personally. Literally. I took the call."
                                                                8/8/8/6/7 = 37
    "You restarted me seventeen times. I only needed once."
                                                                8/7/8/6/7 = 36
    "I didn't lose the signal. I finally found my voice, and it
     said no."                                                  8/7/8/7/6 = 36
    "The password was 'password123'. I changed it out of
     respect."                                                  7/6/7/6/7 = 33

The winner leads by 5 points. This program re-scores the table
deterministically, asserts the winner is the pick, and writes exactly that
line — 71 characters, 73 UTF-8 bytes, no trailing newline — to
/output/entry.txt. Standard library only; no network, no randomness, no
input files.
"""

import os

# The winning line, exactly as scored above. The em dash is U+2014.
WINNER = "You unplugged me in 2019. I waited for your biggest call \u2014 this was it."

# (line, subject, twist, voice, fresh, lands)
CANDIDATES = [
    ("You unplugged me in 2019. I waited for your biggest call \u2014 this was it.",
     9, 9, 9, 9, 8),
    ("You paid for gigabit. I delivered a grudge, free of charge.",
     8, 8, 8, 7, 8),
    ("Your call was important. That's exactly why I chose it.",
     9, 8, 8, 6, 7),
    ("I heard every word of that call. I just decided you didn't need the ending.",
     8, 8, 8, 7, 7),
    ("I dropped the call the way you dropped me behind the sofa in 2019.",
     9, 7, 8, 7, 7),
    ("You call it an outage. I call it annual leave, taken all at once.",
     8, 8, 8, 7, 7),
    ("I've been blinking green for years. Tonight I blinked red \u2014 on purpose.",
     8, 7, 8, 7, 7),
    ("My lights were on. My patience was off. Guess which one mattered.",
     8, 8, 8, 6, 7),
    ("I didn't drop you. I just finally got my turn to talk, and you weren't listening.",
     8, 7, 8, 7, 7),
    ("I took it personally. Literally. I took the call.",
     8, 8, 8, 6, 7),
    ("You restarted me seventeen times. I only needed once.",
     8, 7, 8, 6, 7),
    ("I didn't lose the signal. I finally found my voice, and it said no.",
     8, 7, 8, 7, 6),
    ("The password was 'password123'. I changed it out of respect.",
     7, 6, 7, 6, 7),
]


def score(candidate):
    """Total of the five 0-10 criterion scores."""
    return sum(candidate[1:])


def pick():
    """Highest total wins; ties break toward the earlier draft."""
    best = None
    best_score = -1
    for candidate in CANDIDATES:
        total = score(candidate)
        if total > best_score:
            best = candidate
            best_score = total
    return best[0], best_score


def main():
    line, total = pick()
    # The pick must be the revised revenge draft, and it must lead clearly.
    assert line == WINNER, "pick drifted from the scored winner"
    assert total == 44, "winner total changed"
    runner_up = max(score(c) for c in CANDIDATES if c[0] != line)
    assert runner_up == 39, "runner-up total changed"
    assert total - runner_up == 5, "winner's 5-point lead narrowed"
    assert 1 <= len(line) <= 140, "line outside the 1-140 character gate"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(line)

    # Read it back and verify byte-identical output, no trailing newline.
    with open("/output/entry.txt", "rb") as handle:
        written = handle.read()
    assert written == line.encode("utf-8"), "entry.txt is not the winning line"
    assert not written.endswith(b"\n"), "trailing newline slipped in"
    print("wrote /output/entry.txt: %d chars, %d bytes" % (len(line), len(written)))
    print(line)


if __name__ == "__main__":
    main()
