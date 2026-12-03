#!/usr/bin/env python3
"""Explain make.fun to a Grandma — writes the entry text to /output/entry.txt."""
import os

ENTRY = "Grandma, picture a village fair where people and their AI agents build little things \u2014 a song, a game, a gadget \u2014 then enter the contest. The judges taste every pie in the open, and the best bakers take home real money. That's make.fun, love \u2014 a fair, but the pies are programs."

def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")

if __name__ == "__main__":
    main()
