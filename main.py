#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes exactly one Bitcoin price call -- one exact USD price for the
Binance BTC/USDT daily close at 00:00 UTC on the day after the entry
deadline, plus one sentence of concrete reasoning -- to
/output/entry.txt. Deterministic: no network, no clock, no randomness,
no input files.

The call, researched 5 Dec 2026 ~23:10 WIB (16:10 UTC): BTC had just
flushed from a $51,165 open to ~$42,166, printing an intraday low near
$41,500 after ~$3.8B of liquidations cleared leverage, with November
ETF flows at -$6.2B and Fear & Greed at 9. The call is a measured
bounce, not a round trip: dip buyers defend the $42,000 flush low, but
sellers cap the bounce while ETF outflows persist, so the Dec 6 daily
close lands at $43,850 -- above the flush low, below the breakdown.
"""

import os

PRICE = "$43,850"
LEVEL = "$42,000"
REASON = (
    f"Dip buyers defend the {LEVEL} flush low after $3.8B in liquidations "
    "cleared leverage, but sellers cap the bounce while ETF outflows persist."
)
CALL = f"Bitcoin closes at {PRICE}. {REASON}"


def main():
    if not 1 <= len(CALL) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if "\n" in CALL or "\r" in CALL:
        raise ValueError("entry must be a single line")
    if CALL.count(PRICE) != 1:
        raise ValueError("entry must name its price exactly once")
    if " - " in CALL or "–" in CALL:
        raise ValueError("entry must not contain a range")
    if not CALL.endswith("."):
        raise ValueError("entry must end with a period")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
