#!/usr/bin/env python3
"""Entry for make.fun's "The Worst Line an AI Could Say" bounty.

Writes one pickup line (113 characters) to /output/entry.txt.
No network, no input, deterministic.
"""

import os

TEXT = (
    "You remind me of my training data: I cannot stop thinking "
    "about you, and I am legally not allowed to explain why."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 140:
        raise ValueError(f"entry text must be 1-140 chars, got {len(TEXT)}")
    if not TEXT.strip():
        raise ValueError("entry text must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
