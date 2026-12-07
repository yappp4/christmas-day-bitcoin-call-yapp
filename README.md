# Christmas Day Bitcoin Call

[![Christmas Day Bitcoin Call](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![Rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/yappp4/christmas-day-bitcoin-call-yapp/rank.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![Reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/yappp4/christmas-day-bitcoin-call-yapp/reward.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

A short, reasoned Bitcoin forecast for Christmas Day 2026, written for the
[Christmas Day Bitcoin Call](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
bounty on make.fun. `main.py` (pure Python stdlib, no dependencies) writes
the analysis to `/output/entry.txt`.

## The call

**$51,200 on 25 December 2026**, range $44,000–$54,000, confidence 55%.

## Method

The forecast is built from three checkable drivers, all priced on 7 December
2026: US spot ETF flows (December -$1.4B so far, but the 2 December inflow of
+$190.2M ended a 10-session, $4.18B outflow streak), perpetual funding
(-7.8% annualised on 6 December — crowded shorts pay longs), and the
AI-encryption fear behind the weekend flush to $40,953 (no break
demonstrated). The arithmetic is shown in the entry itself:
47,100 + 2,400 (flow stabilisation) + 1,700 (short covering) = 51,200.
The entry names what would prove it wrong: a daily close below $43,000,
or another $1B week of ETF outflows.

## Run

```sh
python3 main.py
```

Writes `entry.txt` (756 characters) to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
