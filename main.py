#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — writes the call to /output/entry.txt."""

import os

# The line is the whole entry: a single committed short call on ETH for the
# next trading day — direction, one checkable catalyst (today's Fed decision,
# landing while the BN254 quantum scare has sellers in control after $365M of
# ETF outflows last week), a $1,400 target, and one exact invalidation level:
# a daily close above $1,467.
# Prices grounded 2026-12-09 ~09:15 WIB: ETH ~$1,433 (24h range $1,407–$1,467;
# Dec 8 high $1,467.2), down ~13% in 7 days, Fear & Greed 7/100.
ENTRY = "Short ETH tomorrow: today's Fed decision lands while the BN254 quantum scare still has sellers in control after $365M of ETF outflows. Target $1,400; wrong on a daily close above $1,467."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
