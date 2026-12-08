#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Invented memecoin: Procrasticoin.
Writes a single funny pitch line to /output/entry.txt.
"""

from pathlib import Path

# The pitch line: one invented memecoin name + one funny sentence.
LINE = (
    "Procrasticoin: the only coin whose whitepaper is a sticky note "
    "that says 'do it tomorrow' - holders have been reading it since 2021."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
