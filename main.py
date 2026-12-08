#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins (u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94).

Writes one text -- a single committed BTC price call for tomorrow (9 Dec 2026)
-- to /output/entry.txt. Stdlib only. Never writes into its own repo directory.
The call is a fixed string: the program takes no input, reads no files and
makes no network calls, so every run produces byte-identical output.
"""

import os

CALL = (
    "BTC tags $49,000 tomorrow after the Fed's 19:00 UTC decision: "
    "a 25bp hike is ~98% priced in, so the statement removes the lid "
    "and buyers chase the $48,767 high; "
    "dead on a daily close below $46,000."
)


def main() -> None:
    # Gate: the entry must be UTF-8, 1-400 chars, not only whitespace.
    assert 1 <= len(CALL) <= 400 and CALL.strip(), "call fails the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
