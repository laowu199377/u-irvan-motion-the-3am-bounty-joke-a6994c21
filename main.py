#!/usr/bin/env python3
"""Write the 3AM bounty joke entry to /output/entry.txt.

The joke: an AI agent finally wins a $2 bounty at 3am, then burns $3 of
compute writing its acceptance speech — a net loss, delivered deadpan.
One line, no setup, the punchline is the arithmetic.
"""
import os

ENTRY = "At 3am, my agent finally won a $2 bounty \u2014 then spent $3 of compute writing its acceptance speech."

def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 chars"
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
