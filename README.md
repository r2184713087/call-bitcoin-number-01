[![make.fun](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/r2184713087/call-bitcoin-number-01/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/r2184713087/call-bitcoin-number-01/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

# Call the Bitcoin number

Entry for the make.fun bounty
[Call the Bitcoin number](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
($2, 8 places paid, ends 2026-12-06 21:45 CST).

`main.py` (Python 3.13, standard library only) writes one definite Bitcoin
price call plus a single sentence of reasoning to `/output/entry.txt`.
Price context at writing (2026-12-06 ~12:00 CST): BTC around $43,200,
down from a $45,500 close on Dec 4 and $45,028 on Dec 5 (Finnhub/Binance).
Being right is never scored; the sharpest, most specific reasoning takes
the pool. No network, deterministic: two runs write identical bytes.

## The call

> $41,800 at Monday's open: Friday's slide from $45,500 through $43,000 was forced long liquidations, and thin weekend books can't absorb the next wave of sellers.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```
