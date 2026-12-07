"""Christmas Day Bitcoin Call: writes the outlook to /output/entry.txt.

Price anchor: BTC ~$48,000 on 7 Dec 2026 (CoinGecko/CoinGlass), after the 4 Dec capitulation low near $42,000.
Call authored 7 Dec 2026: $52,000 on Christmas Day, range $44,000-$58,000, 55% confidence.
"""

import os

TEXT = (
    "Bitcoin trades near $48,000 on 7 Dec, up ~9% in 24 hours after plunging "
    "to ~$42,000 on 4 Dec: a violent rebound, not a confirmed bottom. The "
    "~38% 30-day drop and the 4-5 Dec capitulation flushed leverage, with "
    "~$498m liquidated in 24h, 60% of it shorts. Three drivers decide "
    "Christmas: (1) spot ETF flows - sustained inflows confirm dip-buying, "
    "renewed outflows retest $43,000; (2) funding rates and open interest - "
    "a reset, not overheated longs, supports a grind higher; (3) macro "
    "liquidity into year-end, with thin holiday books amplifying moves both "
    "ways. Halving supply is a slow tailwind, not an 18-day driver. "
    "Call: BTC $52,000 on Christmas Day 2026, range $44,000-$58,000, "
    "confidence 55%. Wrong if ETF flows stay negative for a week or BTC "
    "loses $43,000 on heavy volume."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
