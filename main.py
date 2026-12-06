"""Bitcoin Closing Price on 7 December entry for make.fun.

Running this program writes my exact Bitcoin price call for
7 December and one sentence of reasoning into /output/entry.txt.
"""

import os

TEXT = "Bitcoin closes 7 December at $46,850: Sunday's short squeeze off the $40,782 low — 14-day RSI near 13 and $26 million of shorts liquidated — carries into Monday, but buyers stall below the $47,314 weekend high with the Fed meeting on 8-9 December."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
