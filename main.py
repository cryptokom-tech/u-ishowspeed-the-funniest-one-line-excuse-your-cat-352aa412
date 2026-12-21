#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over (make.fun).

Writes one funny one-line excuse, in the cat's own voice, to /output/entry.txt.
Stdlib only, no network, deterministic.
"""
import os
import sys

LINE = (
    "You put your coffee where my tail goes. "
    "This is not an accident, it is a zoning dispute."
)


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= 280:
        print(f"entry must be 1-280 chars, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    # Brief bans links and lists: reject them outright so a bad line
    # fails loudly instead of silently passing the gate.
    for banned in ("http://", "https://", "www.", "@"):
        if banned in text:
            print(f"entry must not contain links or mentions ({banned})", file=sys.stderr)
            return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
