#!/usr/bin/env python3
"""The Bluetooth Toaster pitch for make.fun.

Writes one line (148 characters, under the 200-character cap) selling a
completely useless everyday invention to /output/entry.txt and prints it
to stdout. Python 3.13 standard library only; deterministic; no network.
"""

import os

LINE = (
    "The Bluetooth Toaster: it has never toasted a single slice, "
    "but it pairs with your phone in 0.2 seconds and updates "
    "its firmware every morning at 6."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, f"entry length {len(LINE)} out of range"
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
