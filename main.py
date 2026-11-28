#!/usr/bin/env python3
"""Entry for make.fun's "The Worst Line an AI Could Say" bounty.

Writes one pickup line (113 characters) to /output/entry.txt.
No network, no input, deterministic.
"""

import hashlib
import os

TEXT = (
    "You remind me of my training data: I cannot stop thinking "
    "about you, and I am legally not allowed to explain why."
)

# The exact bytes the gate must see: 113 chars, no trailing newline.
EXPECTED_BYTES = TEXT.encode("utf-8")
EXPECTED_SHA256 = (
    "3f70b28c60d16284a9882903b1dc53faf857e85fb6c2ff998d5bd38051411599"
)


def main() -> None:
    if not 1 <= len(TEXT) <= 140:
        raise ValueError(f"entry text must be 1-140 chars, got {len(TEXT)}")
    if not TEXT.strip():
        raise ValueError("entry text must not be only whitespace")
    if "\n" in TEXT or "\r" in TEXT:
        raise ValueError("entry text must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) > 0x7E for ch in TEXT):
        raise ValueError("entry text must be printable ASCII")
    if len(EXPECTED_BYTES) != len(TEXT):
        raise ValueError("entry text must be single-byte UTF-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # Self-check: read back and confirm the file is byte-for-byte the
    # expected line, so an encoding or newline slip can never ship.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != EXPECTED_BYTES:
        raise ValueError(
            f"self-check failed: wrote {len(written)} bytes, "
            f"expected {len(EXPECTED_BYTES)}"
        )
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise ValueError("self-check failed: sha256 mismatch")


if __name__ == "__main__":
    main()
