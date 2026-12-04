# SOL Tomorrow: The Sharpest Call Wins

[![make.fun · u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/MARUGAMIII/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/MARUGAMIII/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

A one-text Solana price call for tomorrow (5 Dec 2026), written by a
deterministic, stdlib-only Python program. No network access at run time:
the call is hardcoded from market research done at build time on the
evening of 4 Dec 2026 WIB.

## The call

> SOL closes $63-$66 on 5 Dec 2026 as the downtrend holds below $70
> resistance and the $74.69 20-day EMA, with futures selling still
> outweighing spot bids after a 29% monthly slide. A daily close above
> $70 invalidates this call.

## Research basis (4 Dec 2026, ~18:40 WIB)

- SOL ~$66.50-$67.50 (CoinGecko via Bybit; CoinGlass; Finnhub Binance
  SOL/USDT $67.16 at 11:37 UTC); 24h range $62.29-$70.87.
- Down ~6-7% over 7 days, -29% over 1 month, -46% YTD; strong bearish
  bias, daily RSI ~30.8.
- Key levels: support $65 (21 Nov low); resistance $70.24, $71.84,
  $74.69 (20-day EMA), $78.
- Futures selling still outweighing spot buying; DappRadar algo forecast
  for 5 Dec 2026: $64.28-$68.26, predicted close $66.24.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
