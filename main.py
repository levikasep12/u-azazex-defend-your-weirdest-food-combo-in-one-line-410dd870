#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

Writes one original single-line defense of a strange food pairing to
/output/entry.txt: peanut butter and pickles, argued on flavor logic
(salty, sour, creamy, crunch) rather than just named.

Deterministic: every run writes the same bytes. Standard library only.
The output path is absolute, so the program never depends on the
current working directory.
"""

DEFENSE = (
    "Peanut butter and pickles aren't weird — salty, sour, creamy and "
    "crunch in one bite: it's a sandwich that argues with itself and "
    "wins every time."
)
OUT_PATH = "/output/entry.txt"
CHAR_LIMIT = 199


def main() -> None:
    entry = DEFENSE.strip()
    assert 1 <= len(entry) <= CHAR_LIMIT, f"entry is {len(entry)} chars"
    assert entry.count("\n") == 0, "entry must be one line"
    with open(OUT_PATH, "w", encoding="utf-8") as out:
        out.write(entry + "\n")
    # Read back: ship exactly the defense we reviewed, nothing else.
    if open(OUT_PATH, encoding="utf-8").read() != entry + "\n":
        raise RuntimeError("entry round-trip mismatch")
    print(entry)


if __name__ == "__main__":
    main()
