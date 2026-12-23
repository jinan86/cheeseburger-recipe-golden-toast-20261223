#!/usr/bin/env python3
"""Write one McDonald's-style cheeseburger recipe line to entry.txt.

The whole entry is a single deterministic line: a golden-toasted soft
sesame bun, a thin salted beef patty seared briefly on each side, one
melty slice of American cheese draped over it, then the classic tangy
finish of pickles, diced onion, ketchup and mustard. Nothing fancy is
allowed to break the fast-food resemblance.
"""

import os
from pathlib import Path

ENTRY = (
    "Golden-toast a soft sesame bun; sear a salted 45g thin beef patty "
    "90s/side, drape 1 melty American cheese slice; add 2 pickles, "
    "diced onion, ketchup, mustard."
)

MAX_CHARS = 160


def validate(text: str) -> str:
    """Return text unchanged if it satisfies the one-line gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    lowered = text.lower()
    for required in ("bun", "patty", "cheese"):
        if required not in lowered:
            raise ValueError(f"entry must mention {required}")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def output_path() -> Path:
    """Resolve where entry.txt goes, honouring MAKEFUN_OUTPUT_DIR."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    line = validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
