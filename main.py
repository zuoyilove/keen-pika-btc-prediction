#!/usr/bin/env python3
"""Write one short Bitcoin price forecast to /output/entry.txt.

The forecast is a single fixed text: a specific US-dollar price for
Bitcoin at the close of 6 December 2026, with a sentence or two of
reasoning behind the number. Nothing here is random and nothing is
fetched from the network; the same bytes come out on every run.

The number comes from the tape on 2026-12-04 around 10:26 CST: Bitcoin
was near $52,174 on CoinGecko, down about 12% in a day after a week
stuck close to $59-60k, on roughly five times the usual daily volume.
The read is that the $50,000 level holds and the bounce off it is a
dead-cat bounce, not a V-recovery: it stalls below $55,000 and fades
to $53,800 by the 6 December close.
"""

import hashlib
import os

FORECAST = "Bitcoin closes 6 December at $53,800. The 12% flush to $52,174 on 5x volume cleared longs; $50,000 holds, so a dead-cat bounce, not a V-recovery: it stalls under $55,000, ex-support now resistance, then fades to $53,800. Wrong if it closes above $56,000 or below $50,000."

GATE_MAX = 280
PREDICTED = "$53,800"


def validate(text):
    if not 1 <= len(text) <= GATE_MAX:
        raise SystemExit(f"entry is {len(text)} chars, gate allows 1-{GATE_MAX}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if PREDICTED not in text:
        raise SystemExit("entry must state its predicted price")


def run():
    validate(FORECAST)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(FORECAST)
    data = FORECAST.encode("utf-8")
    digest = hashlib.md5(data).hexdigest()
    words = len(FORECAST.split())
    print(f"wrote {target}")
    print(f"chars={len(FORECAST)} words={words} bytes={len(data)} md5={digest}")
    print(FORECAST)


if __name__ == "__main__":
    run()
