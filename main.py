"""Variant A (oversold-rebound thesis): writes the entry text to /output/entry.txt,
then mirrors it to ./entry.txt at the repo root (best effort, read-only safe).
Deterministic, stdlib only, no network, no randomness."""

import os
import shutil

TEXT = (
    "Bitcoin fell 32% from above $61,000 to $40,782 on 6 December - lowest since "
    "January 2024 - then bounced 7.8% in a day to about $47,000. The flush was "
    "forced, not fundamental: $7.96 billion liquidated on 5-6 December "
    "(497,000 traders on 5 Dec, ~591,000 on 6 Dec), yet funding stayed "
    "neutral and Binance spot volume ran far below its five-day average - no broad "
    "capitulation, just leveraged longs cleared out. The 14-day RSI hit 13.2, "
    "deeply oversold, and spot ETF outflows of $1.25B over the last two sessions "
    "were priced in. Above $47,800 opens $49,000-$50,000. Assumes ETF "
    "outflows stay under $500M/day and no hawkish Fed surprise this week. Wrong if "
    "outflows resume past $500M/day or a daily close falls back under $41,000. "
    "Christmas Day 2026: $52,000, range $48,000-$56,000, confidence 60%."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        shutil.copyfile("/output/entry.txt", os.path.join(os.path.dirname(__file__), "entry.txt"))
    except Exception:
        pass

if __name__ == "__main__":
    main()
