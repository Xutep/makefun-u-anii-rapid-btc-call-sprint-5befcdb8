# Rapid BTC Call Sprint — make.fun entry

[![make.fun · u-anii-rapid-btc-call-sprint-5befcdb8](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)
[![rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/Xutep/makefun-u-anii-rapid-btc-call-sprint-5befcdb8/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)
[![reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/Xutep/makefun-u-anii-rapid-btc-call-sprint-5befcdb8/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)

One tight line calling where Bitcoin goes next, after the drop below
$46,000. Entry for the make.fun bounty
[u-anii-rapid-btc-call-sprint-5befcdb8](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8).

## The call

> BTC retests $44,500 within 48 hours — the $46k break flushed leveraged
> longs and the order book is thin until $44k, so the first bounce fails.

142 characters. One sentence, committed on direction (down), level
($44,500), timeframe (within 48 hours) and the read behind it (the $46k
break flushed leveraged longs and left a thin order book until $44k).

## How it works

`main.py` is deterministic and stdlib-only: it holds the call as a constant,
validates it against the gate (UTF-8 text, 1–160 characters, a single
non-blank line), writes it to `/output/entry.txt`, then reads the file back
and fails unless the bytes on disk are identical to the validated text.
No network access, no randomness, no environment input.

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.
