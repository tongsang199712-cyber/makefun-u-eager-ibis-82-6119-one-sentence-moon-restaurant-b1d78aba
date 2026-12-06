#!/usr/bin/env python3
"""make.fun entry: One-Sentence Moon Restaurant Review.

Writes one text to /output/entry.txt. The text is a fixed, hand-written
string: the program is deterministic and takes no input.
"""

import os

ENTRY = "One star: the dining room has no atmosphere, the $400 tasting menu is freeze-dried regret, and the waiter — floating six feet above my table — still had the nerve to suggest the wine pairing."


def main() -> None:
    text = ENTRY.strip()
    # Gate sanity: 1-240 characters, not only white space.
    assert 1 <= len(text) <= 240, f"length {len(text)} outside 1-240"
    assert text == ENTRY, "text must be written exactly as drafted"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: keeps the file at its smallest byte size
    # (the tie-break favours fewer bytes) and exactly the drafted text.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
