#!/usr/bin/env python3
"""Write a single Bitcoin price call for tomorrow to /output/entry.txt."""

import os

TEXT = (
    "$40,850: Bitcoin breaks its nearby intraday support as capitulation "
    "selling and forced liquidations continue after today's sharp plunge, "
    "pushing price toward the next major demand zone before a relief bounce."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280, "entry text must be within the length limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
