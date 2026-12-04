#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun program/v1 entry.

Writes one short SOL price call for 5 Dec 2026 to /output/entry.txt.
Deterministic, stdlib-only, no network: the call is hardcoded from research
done at build time (evening of 4 Dec 2026 WIB).

Research basis (4 Dec 2026, ~18:40 WIB):
  * SOL ~$66.50-$67.50 (CoinGecko via Bybit ~$66.57-$67.48; CoinGlass
    $66.29-$67.47; Finnhub Binance SOL/USDT $67.16 at 11:37 UTC).
  * 24h range $62.29-$70.87; 4 Dec day range $66.59-$69.90, open $68.77.
  * Down ~6-7% over 7 days, -29% over 1 month, -46% YTD; strong bearish
    bias on daily/weekly timeframes, daily RSI ~30.8.
  * Key levels: support $65 (21 Nov low) / $65.74; resistance $70.24 (R1),
    $71.84, $74.69 (20-day EMA), $78 (upper Bollinger band).
  * Futures selling still outweighing spot buying (Coinpedia/TradingView,
    1 Dec 2026); DappRadar algo forecast for 5 Dec 2026: $64.28-$68.26,
    predicted close $66.24.

Revision check (4 Dec 2026, ~18:40 WIB, reviser pass):
  * Live re-check, same evening: SOL ~$66.29-$67.47 (CoinGlass, data
    16:13-16:28 UTC+8); Bybit $66.61 at 18:04 GMT+8; Finnhub Binance
    SOL/USDT $67.16 at 11:37 UTC; Darvas composite $67.07 at 07:49 UTC.
    Still inside the builder's ~$66.50-$67.50 band, still below the $70
    resistance and the $74.69 20-day EMA, still ~-29% over 1 month.
  * No material move (not above $70, not below $63), so the v1 call text
    is kept unchanged: close $63-$66 on 5 Dec 2026, invalidated by a
    daily close above $70.
  * This revision adds a hard self-check (validate_entry) so the program
    fails loudly instead of silently writing an invalid entry, and
    documents the live re-check above.
"""

import os
import re

ENTRY = (
    "SOL closes $63-$66 on 5 Dec 2026 as the downtrend holds below $70 "
    "resistance and the $74.69 20-day EMA, with futures selling still "
    "outweighing spot bids after a 29% monthly slide. "
    "A daily close above $70 invalidates this call."
)

TARGET_DATE = "5 Dec 2026"
MIN_LEN = 1
MAX_LEN = 300


def count_sentences(text: str) -> int:
    """Count sentences by terminal punctuation (. ! ?), ignoring decimals
    such as $74.69 by splitting on punctuation followed by whitespace."""
    parts = [p for p in re.split(r"[.!?]\s+", text.strip()) if p.strip()]
    return len(parts)


def validate_entry(text: str) -> None:
    """Hard self-check: fail loudly if the entry breaks any gate."""
    assert MIN_LEN <= len(text) <= MAX_LEN, (
        f"entry length {len(text)} outside {MIN_LEN}-{MAX_LEN} chars"
    )
    assert TARGET_DATE in text, f"entry missing target date {TARGET_DATE!r}"
    n = count_sentences(text)
    assert 1 <= n <= 2, f"entry has {n} sentences, expected 1-2"


def main() -> None:
    validate_entry(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
