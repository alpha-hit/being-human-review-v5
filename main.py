"""Funniest one-line review of being human, round 5.

Rounds 3 and 4 plateaued in mid-field (1521/4407, then 1475/4683)
with product-metaphor twists, and the lines ranked nearby leaned on
subscription, no-manual, and snack angles. This round drops every
one of those frames and goes for a small physical scene instead:
specific, visual, and over before the reader can brace for it.

Three original candidates were drafted for this round:

1. "Four stars: bit my own cheek at lunch, then bit the exact
   swelling at dinner - 32 teeth, zero coordination, would chew
   again." (with an em dash before the count)
   CHOSEN. Two timed beats, an exact tooth count, the escalation
   from bite to re-biting the swelling, and a reviewer's closing
   verdict ("would chew again") that forgives the product anyway.
   Shortest of the three and the only one with a physical gag.

2. "Three stars: I can quote a stranger's insult from 2016 word
   for word, but not why I opened the fridge 10 seconds ago -
   perfect archive, broken search bar."
   Rejected: the memory contrast is specific, but fridge-door
   forgetting is a well-worn setup and the archive/search-bar
   closer explains the joke instead of landing a new one.

3. "Three stars: six years nodding at my neighbour and I still
   don't know his name, so today I called him 'boss' and he
   called me 'chief' - diplomacy works, introductions don't."
   Rejected: warm and concrete, but it needs two quoted nicknames
   to work, runs longest, and the closer is a summary rather
   than a twist.

The program below is deterministic and uses only the standard
library. It guards the chosen line's shape, prints it, and writes
it to entry.txt for the grader.
"""

import hashlib
import os
from pathlib import Path

ENTRY = (
    "Four stars: bit my own cheek at lunch, then bit the exact "
    "swelling at dinner \u2014 32 teeth, zero coordination, "
    "would chew again."
)

# Pinned measurements of the chosen line (125 chars, 23 words).
PIN_CHARS = 125
PIN_WORDS = 23
PIN_BYTES = 127
PIN_SHA256 = (
    "2614e9be4613f548894cba5adbf6b3658a37c5028d6d5ec910aef46e0600abe5"
)

# The joke's beats, in the order they must land.
BEATS = [
    "Four stars:",
    "bit my own cheek at lunch",
    "bit the exact swelling at dinner",
    "32 teeth, zero coordination",
    "would chew again.",
]

# Frames from earlier rounds and near neighbours: keep them out.
FORBIDDEN = [
    "subscription",
    "manual",
    "snack",
    "planner",
    "alarm",
    "rebook",
    "itemized",
    "being human is",
]


def guard(entry):
    """Raise AssertionError if the entry drifts from its shape."""
    assert entry and entry == entry.strip()
    assert "\n" not in entry and "\r" not in entry
    assert entry.count(".") == 1 and entry.endswith(".")
    assert "!" not in entry and "?" not in entry
    assert len(entry) == PIN_CHARS, len(entry)
    assert len(entry) < 198
    assert len(entry.split()) == PIN_WORDS
    raw = entry.encode("utf-8")
    assert len(raw) == PIN_BYTES
    assert hashlib.sha256(raw).hexdigest() == PIN_SHA256
    lowered = entry.lower()
    for phrase in FORBIDDEN:
        assert phrase not in lowered, phrase
    cursor = -1
    for beat in BEATS:
        found = entry.find(beat, cursor + 1)
        assert found > cursor, beat
        cursor = found
    # The verdict must sit in the final stretch, after the gag.
    assert entry.index("would chew again") > len(entry) * 3 // 4


def emit(entry):
    """Write entry.txt (grader dir if given) and print the line."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    folder.mkdir(parents=True, exist_ok=True)
    payload = (entry + "\n").encode("utf-8")
    target = folder / "entry.txt"
    target.write_bytes(payload)
    assert target.read_bytes() == payload
    print(entry)


def main():
    guard(ENTRY)
    emit(ENTRY)


if __name__ == "__main__":
    main()
