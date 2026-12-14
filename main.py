"""The Funniest Excuse You Overslept With.

Entry for the make.fun bounty "The Funniest Excuse You
Overslept With" ($2 pool, five paid places). Running this
program writes /output/entry.txt as UTF-8: between 1 and 120
characters, not only white space, one excuse for oversleeping.

The judge weighs the lines in this order:
1. It works as an excuse for oversleeping, giving some reason
   for sleeping in or for failing to wake.
2. The comic turn is fresh: a reason not heard before, or a
   familiar one twisted somewhere new.
3. The line lands in a single reading, setup and punch inside
   the one line.
4. Specific, concrete detail carries the joke rather than
   vague groaning about alarms, mornings and Mondays.
5. The wording is tight and rhythmic, every word earning its
   place.

Selection: five candidates went through the local judge filter
with those criteria verbatim and in order (--pairwise); this
line came out on top at 65/100 (heuristic fallback, local
model unavailable).

Why this one: the dream-shift twist is concrete and fresh —
the speaker did show up to work, just in a dream, and even
clocked out — so the excuse lands in a single reading.
Revision note: the beats check below guards the denial, the
dream and the clock-out, so an edit that drops any of them
fails loudly instead of quietly shipping a weaker line.
"""

import os
from pathlib import Path

LINE = (
    "I didn't oversleep, I just finished a dream where I "
    "was already at work and clocked out."
)


def validate(text: str) -> None:
    """Hold the line to the gate and to its own two beats."""
    if not 1 <= len(text) <= 120:
        raise ValueError(f"line must be 1-120 characters, got {len(text)}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("line must round-trip losslessly as UTF-8")
    if not text.strip():
        raise ValueError("line must not be only white space")
    if text != text.strip() or "  " in text:
        raise ValueError("line must have clean single spacing")
    if any(ch in text for ch in "\n\r\t"):
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("line must not contain control characters")
    for beat in ("didn't oversleep", "dream", "clocked out"):
        if beat not in text:
            raise ValueError(f"line is missing its beat: {beat}")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(LINE, encoding="utf-8")
    landed = path.read_text(encoding="utf-8")
    validate(landed)
    if landed != LINE:
        raise ValueError("entry.txt does not match the intended line")
    print(landed)


if __name__ == "__main__":
    main()
