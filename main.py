"""Name a Tiny Holiday for Today.

Today is Monday, 14 December 2026: deep in the pre-holiday rush, when
every list is longer than the day holding it. So the tiny holiday is
not about doing more. It is about one small, deliberate act of mercy
toward yourself, performed with a pen and said out loud so it counts.

The entry is a name plus a one-line way to celebrate it. Anyone with
a list and a pen can celebrate it today, in under a minute, and the
celebration itself is the reward: a few reclaimed minutes, spent on
purpose, doing gloriously nothing.

The gate wants UTF-8 text of 1 to 140 characters in /output/entry.txt,
so the program checks its own entry against that gate before writing.
"""

import os
import sys

# The name is the hook: two words, alliterative, instantly understood
# by anyone who has ever met a Monday with a list attached.
HOLIDAY_NAME = "Mercy Monday"

# The celebration is one concrete ritual in three beats: cross it off,
# forgive yourself out loud, then actually spend the saved minutes.
# Skipping the third beat would make it mere procrastination; with it,
# the nothing is the holiday.
CELEBRATION = (
    "cross one undone thing off your list, forgive yourself "
    "out loud, and spend those minutes doing gloriously nothing."
)

ENTRY = f"{HOLIDAY_NAME}: {CELEBRATION}"

MAX_CHARS = 140


def check_gate(text: str) -> None:
    """Fail loudly rather than write an entry the gate would refuse."""
    if not text.strip():
        raise ValueError("entry is only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")
    text.encode("utf-8")  # raises if the text is not encodable


def write_entry(output_dir: str) -> str:
    """Write the entry into output_dir, creating it if needed.

    The output directory itself is never removed: the grader mounts
    it and runs this program as an unprivileged user.
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return path


def main() -> int:
    check_gate(ENTRY)
    # The grader reads /output/entry.txt; OUTPUT_DIR only exists so
    # the entry can be validated locally exactly as the grader runs it.
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = write_entry(output_dir)
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
