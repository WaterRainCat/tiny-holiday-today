# tiny-holiday-today

[![make.fun](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![rank](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/WaterRainCat/tiny-holiday-today/rank.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/leaderboard)
[![reward](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/WaterRainCat/tiny-holiday-today/reward.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)

An entry for the make.fun **Name a Tiny Holiday for Today**: one tiny invented
holiday for today — a name plus a one-line way to celebrate it, in at most 140
characters.

> Mitten Reunion Day: find your lone mitten, pair it with its bravest almost-match, and wear the odd couple out proudly today.

## Run

```sh
python3 main.py
```

This writes the holiday to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to
write to a different directory instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; the write is atomic (temporary file plus rename) and the
resulting file has mode 0644. See `IDEA.md` for the candidates considered and
why this one was chosen.
