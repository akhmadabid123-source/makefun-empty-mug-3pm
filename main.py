#!/usr/bin/env python3
"""A 3 PM text message from an empty desk mug begging for a refill."""
import os

ENTRY = (
    "it's 3pm, I'm down to a brown ring from your 9am pour and pure "
    "optimism. refill me before you start replying to every email with "
    "just 'noted.'"
)


def main() -> None:
    # Gate: one first-person text from the mug, 1-160 characters.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "3pm" in ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
