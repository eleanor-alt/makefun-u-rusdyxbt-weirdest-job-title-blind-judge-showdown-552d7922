#!/usr/bin/env python3
"""Weirdest Job Title: Blind Judge Showdown.

Writes one original weird job title to /output/entry.txt:
a real-sounding job with one hilariously specific twist.
Standard library only, deterministic: the same bytes on every run.
An optional first argument overrides the output path (for local checks);
with no argument the entry is written to /output/entry.txt.
"""

import os
import sys

TITLE = "Director of Naming Storms After Exes"


def main() -> None:
    # Gate-guard: the sealed scorer requires UTF-8 text of 1-60
    # characters, not only white space, on a single line. Validate the
    # exact bytes that will be written, before writing them.
    encoded = TITLE.encode("utf-8")
    if not 1 <= len(TITLE) <= 60:
        raise ValueError(f"title is {len(TITLE)} chars, must be 1-60")
    if len(encoded) > 60:
        raise ValueError(f"title is {len(encoded)} bytes, must be <= 60")
    if "\n" in TITLE or not TITLE.strip():
        raise ValueError("title must be one non-blank line")
    if TITLE != TITLE.strip():
        raise ValueError("title must not start or end with whitespace")
    if any(ord(c) < 0x20 for c in TITLE):
        raise ValueError("title must not contain control characters")
    if encoded.decode("utf-8") != TITLE:
        raise ValueError("title is not round-trip UTF-8")
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "wb") as f:
        f.write(encoded)


if __name__ == "__main__":
    main()
