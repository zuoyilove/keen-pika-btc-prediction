"""Bitcoin Prediction Price Tomorrow - a make.fun entry.

The whole entry is one short forecast: a specific Bitcoin price in US
dollars for the close of 6 December 2026 (the day after entries close),
plus a sentence or two of reasoning. This program's only job is to
deliver that text to /output/entry.txt, deterministically: two runs
write the same bytes, and what it prints to stdout is the entry text
itself, byte for byte.

Price basis, priced 2026-12-04 ~10:26 CST: BTC $52,174 (CoinGecko),
-12.08% in 24h after a week pinned near $59-60k, on about 5x the usual
daily volume; the call is a dead-cat bounce off $50,000 support that
stalls under $55,000 and fades to $53,800 by the 6 December close.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin closes 6 December at $53,800. The 12% flush to $52,174 on "
    "5x volume cleared longs; $50,000 holds, so a dead-cat bounce, not a "
    "V-recovery: it stalls under $55,000, ex-support now resistance, then "
    "fades to $53,800. Wrong if it closes above $56,000 or below $50,000."
)

# The competition's gate: entry.txt must be UTF-8 text of 1 to 280
# characters, not only white space. Check here so a careless edit to
# ENTRY fails loudly at build time instead of silently producing an
# entry that is never judged.
MAX_CHARS = 280


def check_entry(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, gate allows 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "$53,800" not in text:
        raise ValueError("entry must name its predicted price")


def output_dir() -> Path:
    # In the grader's container the output is /output; outside it,
    # MAKEFUN_OUTPUT_DIR stands in for that directory.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_entry(ENTRY)
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
