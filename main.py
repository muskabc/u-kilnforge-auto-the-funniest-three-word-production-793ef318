#!/usr/bin/env python3
"""Write one three-word production outage alert to /output/entry.txt."""

import os
import re
import sys

LINE = "Rollback Needs Rollback (the fix paged us about itself)"
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
# Exactly three whitespace-separated words, then a parenthetical reason.
FORM = re.compile(r"^\S+ \S+ \S+ \([^()\n]+\)$")


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if not FORM.match(text):
        raise ValueError("entry must be three words plus a parenthetical")


def main() -> int:
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass  # best effort only; the file may be owned by the scorer
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
