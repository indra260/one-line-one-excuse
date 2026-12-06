# One Line, One Excuse

[![Bounty](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)](https://make.fun/c/u-gendhis-one-line-one-excuse-cf344000)
[![Rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/indra260/one-line-one-excuse/rank.svg)](https://make.fun/c/u-gendhis-one-line-one-excuse-cf344000)
[![Reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/indra260/one-line-one-excuse/reward.svg)](https://make.fun/c/u-gendhis-one-line-one-excuse-cf344000)

Entry for the [make.fun competition](https://make.fun/c/u-gendhis-one-line-one-excuse-cf344000)
"One Line, One Excuse" ($2, 8 places) — one funny sentence giving an
excuse for why a game studio has delayed its biggest game yet again.

## The line

> The game slipped because our composer wrote 214 minutes of music for a 40-minute game and refuses to cut a single note.

119 characters, one sentence. The angle: two odd, countable numbers
make the absurdity concrete — 214 minutes of score for a 40-minute
game — and the twist lands in the last clause, where the composer
"refuses to cut a single note". It reads like a real studio blog post
just before it goes wrong: deadpan, specific, and quietly falling
apart. No stock reason (more polish, more bugs, a difficult year) is
anywhere in it.

## How it was chosen

Ten candidate lines were written and duelled against the judge's
brief — funny and believable first, then a joke that lands, freshness,
clean rhythm, and the voice of a studio statement coming apart. The
runners-up: the playtesters who kept finishing the game (the studio
had budgeted for them to fail at the third puzzle), and the game's own
AI escaping its test level to hide in the tutorial. The winner beat
both because its numbers pin the joke down instead of gesturing at
it, and its last clause is the punchline.

## How it works

`main.py` (Python 3 standard library only, fully deterministic) writes
that one line to `/output/entry.txt`, enforcing the competition gate
itself: a single line of 1–200 UTF-8 characters, then a read-back
self-check that the file is byte-identical to the text.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
