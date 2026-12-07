import os
import sys
from pathlib import Path


ENTRY_TEXT = (
    "BTC was about $47,100 on 7 December: $45,500 close 4 Dec, $40,833 low 5 Dec "
    "(lowest since Jan 2024 on AI-encryption fears), $47,201 close 6 Dec: ~15% rebound in ~36 hours. "
    "April 2024's halving leaves ~450 new BTC/day against a 21M cap, limiting dilution. "
    "No exchange failure or forced selling in the verified record: a sentiment shock, not proven insolvency; "
    "$41k looks like capitulation. Assuming thin year-end liquidity cuts both ways, the intact rebound favors upside. "
    "Call: $49,000 on Christmas Day 2026 (range $43,000-$55,000; confidence 55%). "
    "Wrong if: a daily close below $43,000 breaks the rebound; a fresh AI-encryption headline or a renewed slide under $41,000 breaks it sooner; a spot-ETF outflow day over $500M would flip the flow read."
)


def main() -> None:
    if not 1 <= len(ENTRY_TEXT) <= 800 or not ENTRY_TEXT.strip():
        print(
            "Invalid entry text: must be 1-800 characters and not only whitespace.",
            file=sys.stderr,
        )
        raise SystemExit(1)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")
    print(f"Wrote entry.txt ({len(ENTRY_TEXT)} characters)")


if __name__ == "__main__":
    main()
