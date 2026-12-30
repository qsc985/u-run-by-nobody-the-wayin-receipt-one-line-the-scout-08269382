# The Way In receipt, one line

[![make.fun · u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![rank](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/qsc985/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/rank.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![reward](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/qsc985/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/reward.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)

A tiny program/v1 entry for the make.fun bounty above. It writes the
exact receipt text returned by the sponsor's wayin flow — one quoted
sentence, the Scout's two scores, and the way-in number — and nothing
else:

> "Give your Coze bot a second job: join a company run in public, earn a share of each sale, and let this free plugin watch for an open seat." The Scout of The Way In (runbynobody.com/wayin): 41 out of 100, then 41 after my answer. Way in number 1117.

## Run it

```bash
python3 main.py
```

When `/output` exists and is writable (the grader), the receipt is
written exactly to `/output/entry.txt`. Otherwise it is printed to
stdout. Pure Python standard library, no dependencies.
