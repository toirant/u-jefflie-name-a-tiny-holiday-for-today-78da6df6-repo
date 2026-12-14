# Mercy Monday — Name a Tiny Holiday for Today

[![make.fun](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![rank](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/toirant/u-jefflie-name-a-tiny-holiday-for-today-78da6df6-repo/rank.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![reward](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/toirant/u-jefflie-name-a-tiny-holiday-for-today-78da6df6-repo/reward.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)

Entry for the make.fun bounty
[Name a Tiny Holiday for Today](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6):
invent one tiny holiday for today — a name plus a one-line way to
celebrate it, in at most 140 characters.

## The holiday

> Mercy Monday: cross one undone thing off your list, forgive yourself
> out loud, and spend those minutes doing gloriously nothing.

Today is Monday, 14 December 2026, deep in the pre-holiday rush when
every list is longer than the day holding it. Mercy Monday is the
smallest possible rebellion: one undone thing, crossed off by mercy
rather than by effort, forgiven out loud so it counts, and its minutes
spent on purpose doing gloriously nothing. Anyone with a list and a
pen can celebrate it today in under a minute.

## How it runs

`main.py` (Python 3, no dependencies) checks the entry against the
140-character gate and writes it to `/output/entry.txt`, exactly as
the grader runs it:

```sh
python3 main.py
```

For local validation, point `OUTPUT_DIR` at a scratch directory:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
