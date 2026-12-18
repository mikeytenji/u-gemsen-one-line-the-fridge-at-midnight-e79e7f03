#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Writes a single one-sentence entry (at most 280 characters) to
entry.txt inside MAKEFUN_OUTPUT_DIR when that variable is set, and to
/output otherwise.

The angle: the midnight fridge reopen is a page refresh. Nobody
reopens a fridge thirty seconds later because they expect new food;
they reopen it the way they refresh a feed, hoping the leftovers have
posted something new. The gesture is exact, the comparison is fresh,
and it needs no explanation.
"""

import os
import sys

ENTRY = (
    "At midnight I reopen the fridge like refreshing a page, hoping "
    "the leftovers have posted something new in the last thirty seconds."
)

# Stock moves the judge brief warns about; the entry must stay clear of
# the sad light, the snack raid and the diet vow, even as single words.
BANNED_STOCK_WORDS = ("light", "raid", "diet", "snack", "calories", "guilt")

# The joke lives in its beat order: exact scene, the refresh comparison,
# the leftovers as posters, then the thirty-seconds punchline closing
# the line. Each beat must appear, in this order, and the last beat
# must be the very end of the text so nothing trails after the payoff.
BEATS = (
    "At midnight I reopen the fridge",
    "like refreshing a page",
    "hoping the leftovers have posted something new",
    "in the last thirty seconds.",
)
PUNCHLINE = BEATS[-1]
MAX_WORDS = 30


def validate(text):
    """Raise ValueError unless text is a clean one-sentence entry."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1 to 280 characters, got %d" % len(text))
    if text != text.strip():
        raise ValueError("entry must not have edge whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    if text.count(".") != 1:
        raise ValueError("entry must be one sentence with one full stop")
    for ch in text:
        code = ord(ch)
        if code < 32 or code > 126:
            raise ValueError("entry must be printable ASCII, found U+%04X" % code)
    lowered = text.lower()
    for word in BANNED_STOCK_WORDS:
        if word in lowered:
            raise ValueError("entry contains banned stock word: %s" % word)
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            "entry must be at most %d words, got %d" % (MAX_WORDS, len(words))
        )
    cursor = 0
    for beat in BEATS:
        found = text.find(beat, cursor)
        if found < 0:
            raise ValueError("entry beats out of order or missing: %r" % beat)
        cursor = found + len(beat)
    if not text.endswith(PUNCHLINE):
        raise ValueError("entry must close on the punchline: %r" % PUNCHLINE)
    return text


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    entry = validate(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != entry:
        raise ValueError("read-back mismatch: %r != %r" % (written, entry))
    validate(written)
    print("wrote %d characters to %s" % (len(written), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
