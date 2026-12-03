#!/usr/bin/env python3
"""Explain make.fun to a Grandma — writes the entry text to /output/entry.txt."""
import os

ENTRY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")

def load_entry():
    with open(ENTRY_FILE, encoding="utf-8") as f:
        return f.read().strip()

def main():
    text = load_entry()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")

if __name__ == "__main__":
    main()
