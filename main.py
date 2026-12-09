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


def main() -> None:
    print(STORY)
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(STORY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
