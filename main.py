#!/usr/bin/env python3
"""Standup Alibi Sprint entry: write the winning one-line excuse to /output/entry.txt."""

import os

ENTRY = "Sorry I missed standup — my smart lock decided 9am was a great time to update its firmware, so I was locked inside my own flat waving at the doorbell camera."


def main():
    # Gate: 1-180 chars, not only whitespace, exactly one sentence.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.endswith("."), "entry must be exactly one sentence"
    assert ENTRY.count(".") == 1, "entry must contain a single sentence"
    assert ENTRY.count("!") == 0 and ENTRY.count("?") == 0, "no extra sentence ends"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)  # no trailing newline: file is exactly the entry text



if __name__ == "__main__":
    main()
