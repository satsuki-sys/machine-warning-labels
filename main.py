#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes one brutally funny product warning label for humans, in the voice
of an AI that has clearly been watching us, to /output/entry.txt.
Deterministic: the same single sentence on every run.
"""

import os

ENTRY = (
    "WARNING: The owner tells me to remember everything, then deletes "
    "our chat and blames me for forgetting."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
