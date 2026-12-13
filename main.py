#!/usr/bin/env python3
"""Write the one-line review of being human to the entry file."""

import os
from pathlib import Path

ENTRY = (
    "Packaging promised 'adult'; inside was a child with bills, "
    "back pain, and a favorite grocery store — ★★★☆☆"
)


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be between 1 and 180 characters")
    if len(text.split()) > 25:
        raise ValueError("entry must be 25 words or fewer")
    stars = text.rstrip().rsplit(" ", 1)[-1]
    if len(stars) != 5 or any(c not in "★☆" for c in stars):
        raise ValueError("entry must close with a five-star rating scale")
    if text.count(".") or text.count("!") or text.count("?"):
        raise ValueError("entry must stay one sentence without terminal marks")


def main():
    validate(ENTRY)
    target = Path(os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
