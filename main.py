#!/usr/bin/env python3
"""Write one Bitcoin price call to /output/entry.txt.

Call the Bitcoin number ($2, ends 2026-12-06 21:45 CST): one definite
Bitcoin price number plus a single sentence of reasoning. Being right is
never scored; the sharpest, most specific reasoning takes the pool.
"""
import os

LINE = "$41,800 at Monday's open: Friday's slide from $45,500 through $43,000 was forced long liquidations, and thin weekend books can't absorb the next wave of sellers."

def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
