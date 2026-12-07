#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes a short, reasoned Bitcoin forecast ending with one price call
for Christmas Day 2026 to entry.txt in the output directory.
Pure stdlib; the output directory comes from MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = (
    "Bitcoin trades at $47,100 on 7 December, up 6.5% in a day but down 21% "
    "in a week after a weekend flush to $40,953, its lowest since January 2024. "
    "Three drivers decide Christmas Day. "
    "First, ETF flows: December is -$1.4B so far after November's record "
    "-$6.2B month, but the 2 December inflow of +$190.2M ended a 10-session, "
    "$4.18B outflow streak. "
    "Second, derivatives: funding is -7.8% annualised on 6 December, so "
    "crowded shorts pay longs. "
    "Third, the flush was driven by fears AI could crack encryption; no break "
    "has been demonstrated. "
    "Call: $51,200 on 25 December, range $44,000-$54,000, confidence 55%. "
    "Maths: 47,100 + 2,400 (flow stabilisation) + 1,700 (short covering) "
    "= 51,200. "
    "Wrong if: a daily close below $43,000, or another $1B week of ETF outflows."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
