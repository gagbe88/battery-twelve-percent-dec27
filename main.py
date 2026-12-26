#!/usr/bin/env python3
"""make.fun entry: Twelve Percent Was a Polite Fiction.

Writes the funniest excuse a phone battery gives for dying at 12 percent.
"""

import os

ENTRY = (
    "Four hours of maps at full brightness, then funny in the group chat: you got "
    "twelve percent and my last opinion. The bus is outside."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
