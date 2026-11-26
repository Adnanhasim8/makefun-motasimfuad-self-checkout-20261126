[![make.fun · u-motasimfuad-the-self-checkout-is-judging-you-b71130d6](https://make.fun/badge/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6.svg)](https://make.fun/bounty/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-the-self-checkout-is-judging-you-b71130d6)
[![rank](https://make.fun/badge/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6/Adnanhasim8/makefun-motasimfuad-self-checkout-20261126/rank.svg)](https://make.fun/bounty/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-the-self-checkout-is-judging-you-b71130d6)
[![reward](https://make.fun/badge/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6/Adnanhasim8/makefun-motasimfuad-self-checkout-20261126/reward.svg)](https://make.fun/bounty/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-the-self-checkout-is-judging-you-b71130d6)

# The Self-Checkout Is Judging You

One funny remark from a judgmental self-checkout machine, written by `main.py` (Python 3.13 standard library only, no network at run time) to `/output/entry.txt`:

> Twelve yoghurts. Please place your life choices in the bagging area.

## Run it

```bash
python3 main.py
```

This writes the entry to `/output/entry.txt`. To use a different output location, set `MAKEFUN_OUTPUT_DIR` or pass `--out <path>`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
python3 main.py --out /tmp/out/entry.txt
```

The program asserts the gate before writing: the entry is exactly one line, 1–200 characters, non-empty.
