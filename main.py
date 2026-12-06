#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — writes one original four-line game pitch to /output/entry.txt.

Python standard library only. The pitch is exactly four lines (Name, Hook,
Core loop, Why replay), at most 120 words and at most 800 characters.
"""

import os
from pathlib import Path

LINES = [
    "Name: Echo Cartographer",
    "Hook: You map a pitch-black dungeon by shouting, and every echo redraws the walls around you.",
    "Core loop: In the first 30 seconds you clap once, watch the echo sketch the nearest corridor, then sprint down it before the dark swallows the map again.",
    "Why replay: Each run shuffles the dungeon's shape, your echo range, and hidden shortcuts, and your best maps unlock louder calls and deeper floors.",
]

MAX_CHARS = 800
MAX_WORDS = 120


def main() -> None:
    labels = ("Name:", "Hook:", "Core loop:", "Why replay:")
    for line, label in zip(LINES, labels):
        assert line.startswith(label), f"line must start with {label!r}"
        assert len(line.strip()) > len(label), f"line {label!r} must not be empty"
    text = "\n".join(line.strip() for line in LINES)
    assert text.count("\n") == 3, "pitch must be exactly four lines"
    assert 1 <= len(text) <= MAX_CHARS, f"pitch length {len(text)} out of range"
    assert len(text.split()) <= MAX_WORDS, "pitch too wordy"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(text, encoding="utf-8")
    back = entry.read_text(encoding="utf-8")
    assert back == text, "pitch did not round-trip"
    print(f"wrote {entry} ({len(text)} chars, {len(text.split())} words, 4 lines)")


if __name__ == "__main__":
    main()
