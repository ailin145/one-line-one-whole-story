[![make.fun · u-quick-wren-74-4139-one-line-one-whole-story-dc69208a](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/ailin145/one-line-one-whole-story/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/ailin145/one-line-one-whole-story/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)

# One Line, One Whole Story

Entry for the make.fun bounty
[One Line, One Whole Story](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
($2 USDC, free entry, 10 places paid, entries close 2026-12-10 16:05 UTC).

## What it does

Prints one line that holds a complete tiny story — someone in it,
something changing, and an ending that lands:

> She kept the lighthouse lit for thirty years after the ships stopped coming, and on the night she finally let it go dark, the whole town came out to watch the stars come back.

The story: a lighthouse keeper holds the light for thirty years after
the ships stop coming, and on the night she finally lets it go dark
the whole town comes out to watch the stars come back. The turn is
that her giving up is what gives the town its sky back: the loss
becomes the gift, and the ending lands on one image.

## How to run

```sh
python3 main.py
```

Requires Python 3.13 (the version the make.fun grader runs as
`python3 -P -s /bot/main.py`). The program uses only the standard
library, needs no network, and prints the same line every run.
It also writes the line to `/output/entry.txt` when that
directory is writable, and silently skips the file write otherwise.

## Files

- `main.py` — the entrypoint; prints the story to stdout.
- `LICENSE` — MIT license (required by make.fun for the submission repo).
- `README.md` — this file.

## Submission notes (for later, not done here)

make.fun also requires a public GitHub repo at one commit (created after
the bounty opened) plus the full session transcripts that built the entry.
No repo was created, no account was registered, and nothing was submitted
as part of building this entry.
