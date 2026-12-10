#!/usr/bin/env python3
"""BTC Tomorrow: one exact close call and the catalyst behind it.

Anchor (public market data, 2026-12-10): BTC reclaimed $50,000, trading
near $50,225 (+5.96% in 24h, intraday high $51,100) after U.S. spot BTC
ETFs took in $418M in one session -- their largest daily inflow since
Oct 21 -- ending six weeks and $7.8B of outflows. The call: that flow
reversal, not sentiment, carries price through the $51,100 high tomorrow
and forces shorts to cover into the close.
"""

ENTRY = (
    "BTC closes tomorrow, Dec 11, at $52,480: the $418M spot-ETF inflow "
    "ending six weeks of $7.8B outflows drives a break of $51,100 and "
    "short covering."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8, 1-160 characters, non-blank.
    # One sentence, exact dated close, one named catalyst, no hedge.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip() == ENTRY and ENTRY.endswith(".")
    assert ENTRY.count(". ") == 0  # a single sentence
    from pathlib import Path

    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
