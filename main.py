#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes a single-sentence museum placard to /output/entry.txt (and prints it).
The placard is 1-280 characters, in the deadpan voice of a curator from 3026
explaining a 2026 robot vacuum cleaner to archaeologists who have never
seen one: a low, disc-shaped domestic servant that patrolled the floor of
its own accord, ingested dust, crumbs, and the occasional sock, and returned
nightly to a dock to recharge, be emptied, and resume its rounds without
complaint or comprehension.
"""

import os

ENTRY = (
    "Robot Vacuum Cleaner, circa 2026: a low, disc-shaped domestic servant that "
    "patrolled the floor of its own accord, ingesting dust, crumbs, and the "
    "occasional sock, and returned nightly to a dock to recharge, be emptied, "
    "and resume its rounds without complaint or comprehension."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, must be 1-280"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be a single sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
