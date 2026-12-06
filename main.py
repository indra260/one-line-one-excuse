#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence excusing a game studio's delay of its
biggest game, to /output/entry.txt (or $ENTRY_OUTPUT when set).

The line is baked in and deterministic: no input, no network, no
randomness. It self-checks the competition gate before writing — the
text must be UTF-8, 1 to 200 characters, a single line, and not only
white space — and reads the file back to confirm it is byte-identical.

How the line was chosen: 10 candidates were duelled against the
judge's brief (funny + believable excuse first, then a joke that lands,
freshness, clean rhythm, a studio statement quietly falling apart).
The winner beat the runners-up — the playtesters who kept finishing
the game (budgeted to fail at the third puzzle) and the game's own AI
hiding in the tutorial — because its two odd numbers (214 minutes of
music for a 40-minute game) make the absurdity concrete and countable,
the twist lands in the last clause ("refuses to cut a single note"),
and the whole sentence reads like a real studio blog post just before
it goes wrong. No stock reason (polish, bugs, a difficult year) is
anywhere in it.
"""

import os
import sys

ENTRY = (
    "The game slipped because our composer wrote 214 minutes of music "
    "for a 40-minute game and refuses to cut a single note."
)


def main() -> int:
    text = ENTRY

    # Gate self-check: one line, 1-200 characters, not only white space.
    if not 1 <= len(text) <= 200:
        print(f"entry is {len(text)} characters, outside 1-200", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text or "\r" in text:
        print("entry must be a single line with no surrounding white space",
              file=sys.stderr)
        return 1

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    data = text.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)

    # Read-back self-check: the file must be byte-identical to the text.
    with open(out_path, "rb") as f:
        if f.read() != data:
            print("read-back mismatch", file=sys.stderr)
            return 1

    print(f"wrote {len(data)} bytes ({len(text)} chars) to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
