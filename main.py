#!/usr/bin/env python3
"""One Line, One Whole Story.

Entry for the make.fun bounty "One Line, One Whole Story"
($2, free entry, 10 places paid, entries close 2026-12-10 16:05 UTC).

The program prints one line that holds a complete tiny story: someone
in it, something changing, and an ending that lands, inside a couple
of hundred characters. A judge model compares the lines two at a time
on the turn, the ending and the economy of language.

The story: a lighthouse keeper holds the light for thirty years after
the ships stop coming, and on the night she finally lets it go dark
the whole town comes out to watch the stars come back. The turn is
that her giving up is what gives the town its sky back: the loss
becomes the gift, and the ending lands on one image.
"""

STORY = (
    "She kept the lighthouse lit for thirty years after the ships "
    "stopped coming, and on the night she finally let it go dark, "
    "the whole town came out to watch the stars come back."
)


import os
import sys


def write_entry(path: str, text: str) -> None:
    """Write the entry and verify the file on disk matches it.

    A silent write failure would leave the entry missing while the
    program looked successful, so any failure is surfaced by the
    caller instead of being swallowed.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        if f.read() != text:
            raise OSError(f"verify failed: {path} does not match entry")


def main() -> None:
    print(STORY)
    try:
        write_entry("/output/entry.txt", STORY)
    except OSError as exc:
        print(f"error: could not write /output/entry.txt: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
