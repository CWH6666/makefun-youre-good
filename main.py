"""Title: You're Good

Drafts considered (GPT multi-draft, critique, judge rounds directed by me):
1. Slept through my birdsong alarm. The real ones have been trying
   for 32 years. - clean self-own, a touch composed.
2. I bought earplugs for my husband's snoring. Turns out they're not
   that specific. - lovely deadpan, familiar earplug premise.
3. Thought it was a truck backing up. My wife says I spent six
   minutes waving it in. - winner: the alarm clearly rang, the dream
   explains sleeping through it, and the witness makes the absurd
   excuse strangely convincing. "You're good" is what you wave.

Revision note: first draft had him mumbling "keep coming"; waving
the truck in is the cleaner, funnier picture.
"""

import os
from pathlib import Path

ENTRY = (
    "Slept through my alarm. Thought it was a truck backing up. "
    "My wife says I spent six minutes waving it in."
)
LIMIT = 140


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {LIMIT}, six minutes of waving)")


if __name__ == "__main__":
    main()
