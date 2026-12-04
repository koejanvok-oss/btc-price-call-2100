#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single BTC/USD price forecast for 21:00 WIB (14:00 UTC) on
5 December 2026, with brief reasoning, to /output/entry.txt.

Grounding (verified live 4 Dec 2026 ~03:28 UTC, CoinGecko + Coinbase +
Binance.US, all agreeing): BTC ~$52,400, -11.6% in 24h on US
quantum-encryption warnings, $2.64B liquidations, 24h range
$50,855-$59,455. Key levels: $51,000 support held, $49,500 breakdown
(a daily close below it opens $44,000), $56,720 7-day midpoint.
"""

import os
import re

FORECAST = (
    "BTC $54,800 at 21:00 WIB, 5 Dec. The -11.6% quantum-fear dump to "
    "~$52,400 flushed $2.64B of longs; forced selling is spent and "
    "$51,000 held. Expect a relief bounce part-way back toward the "
    "$56,720 7-day midpoint. Invalid if a daily close breaks $49,500 "
    "\u2014 then $44,000 opens."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = FORECAST.strip()
    assert 1 <= len(text) <= 280, f"forecast is {len(text)} chars, must be 1-280"
    # One definite call: the forecast must open with a single price + timing.
    assert re.match(r"^BTC \$\d[\d,]* at 21:00 WIB, 5 Dec\.", text), (
        "forecast must open with one price for 21:00 WIB, 5 Dec"
    )
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what the grader reads back must be identical.
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt round-trip mismatch"
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
