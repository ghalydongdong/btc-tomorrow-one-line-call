#!/usr/bin/env python3
"""Entry for make.fun's "BTC Tomorrow: The Sharpest One-Line Call".

Writes one sentence — an exact BTC/USD closing price for tomorrow and
the one catalyst behind it — to /output/entry.txt. Length is inside the
brief's 1-160 character limit. Price basis: BTC ~$48,900 on 10 Dec 2026,
up ~3% as quantum fears eased and ETF inflows returned.
"""

import os

ENTRY = (
    "BTC closes tomorrow at $50,250: ETF inflows are back now that the "
    "quantum scare has faded, and dip buyers will defend the $50,000 line."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
