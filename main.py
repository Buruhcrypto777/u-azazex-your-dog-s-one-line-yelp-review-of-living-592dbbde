#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Why this line works, in my own words:

The joke lands in the first clause. Fetch, seen from the floor, is
not generosity -- it is a man throwing your property away and then
demanding it back, over and over, and calling that a game. A dog
reviewer would absolutely open with that grievance, because in dog
accounting the ball was *his* and the theft keeps happening in
plain sight. That is the Yelp complaint, and it is also the voice:
literal, possessive, keeping score.

Then the review has to turn, because a one-star rant is stock and
this dog plainly is not leaving. The turn is pinned to one exact
household ritual instead of generic owner-love: the phone calls
with his mother, after which the man goes quiet and cries into
the dog's neck. The dog does not understand the call. He only
knows the pattern -- voice on the phone, then wet face in his
fur -- which is how an animal would actually file that memory.
It also quietly explains the four stars: this human is a mess,
but he comes to *me* with it.

The sock is the closing evidence. One sock is always left out,
and the dog reads that not as laundry but as an offering: a small
prey item provided for murder. That misreading is the dog's whole
worldview in miniature -- everything in the house is either stolen
from him, given to him, or a threat -- and it gives the verdict
something concrete to rest on.

"Would rebook" is the Yelp shape worn lightly: a rating up front,
a verdict at the end, and the joke in between doing the work
instead of the format. At 157 characters the line stops while it
is still funny rather than spending the remaining budget.
"""

import os
from pathlib import Path

# The single review line. Kept as one literal so what is judged is
# exactly what is written -- no generation, no randomness, no drift.
REVIEW = (
    "★★★★☆: He throws my ball, then steals it back — rude — "
    "but after calls with his mother he cries into my neck and "
    "leaves one sock out to murder. Would rebook."
)


def main() -> None:
    """Write the review to $OUTPUT_DIR/entry.txt (default /output).

    The two checks below are cheap insurance for the gate: if anyone
    later edits REVIEW into something overlong or multi-line, the
    program fails loudly here instead of silently writing an entry
    that cannot be judged.
    """
    assert 1 <= len(REVIEW) <= 199, f"review is {len(REVIEW)} characters"
    assert "\n" not in REVIEW and REVIEW.strip(), "review must be one line"

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
