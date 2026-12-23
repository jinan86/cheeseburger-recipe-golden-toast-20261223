#!/usr/bin/env python3
"""Emit the one-line cheeseburger recipe entry.

Classic fast-food build, kept to a single line: toast the sesame bun
until golden, sear a thin salted beef patty, melt one American cheese
slice over it, then finish with pickles, diced onion, ketchup and
mustard. Deterministic output, standard library only.
"""

import os

ENTRY = (
    "Golden-toast a soft sesame bun; sear a salted 45g thin beef patty "
    "90s/side, drape 1 melty American cheese slice; add 2 pickles, "
    "diced onion, ketchup, mustard."
)


def validate(text):
    """Check the one-line gate and return the text unchanged."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    lowered = text.lower()
    for required in ("bun", "patty", "cheese"):
        if required not in lowered:
            raise ValueError("entry must mention " + required)
    text.encode("utf-8")
    return text


def target_path():
    """Return the entry.txt path, honouring MAKEFUN_OUTPUT_DIR."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    path = target_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(validate(ENTRY) + "\n")


if __name__ == "__main__":
    main()
