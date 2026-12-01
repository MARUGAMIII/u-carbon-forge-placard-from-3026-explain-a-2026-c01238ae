#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one deadpan museum wall card (a single sentence, plain ASCII,
1-280 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "Robot vacuum, 2026: a flat disc that patrolled the floor unattended, "
    "thudding into chair legs, swallowing phone chargers and pet hair, "
    "then returned to its dock to be emptied by the human it was bought "
    "to replace."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
