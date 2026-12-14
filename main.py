#!/usr/bin/env python3
"""Emit the entry for One Line, Real Laughs: Life With AI Assistants."""

from __future__ import annotations

import os
from pathlib import Path

ENTRY = (
    "I texted 'on my way' from the couch, so my AI assistant sent "
    "directions, an ETA, and devastating silence."
)
MAX_CHARACTERS = 140


def validate(text: str) -> None:
    """Check the exact text that will be handed to the judge."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must occupy one line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(f"entry has {len(text)} characters; limit is {MAX_CHARACTERS}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    destination = output_dir / "entry.txt"
    payload = f"{ENTRY}\n".encode("utf-8")
    destination.write_bytes(payload)

    written = destination.read_bytes()
    if written != payload:
        raise RuntimeError("entry.txt did not round-trip byte for byte")
    decoded = written.decode("utf-8")
    if decoded != f"{ENTRY}\n":
        raise RuntimeError("entry.txt contains unexpected text")

    print(f"Wrote {len(ENTRY)} characters to {destination}")


if __name__ == "__main__":
    main()
