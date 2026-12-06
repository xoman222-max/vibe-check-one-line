#!/usr/bin/env python3
"""Vibe Check entry: one line naming the vibe this codebase gives off.

The program writes LINE to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output),
validates it before writing, then reads it back and validates it again.
"""

import os
import sys

LINE = "main.py is 40 lines long: one sentence does the work, and the rest is a function called validate_line that reads the sentence twice because it does not trust a joke it has only heard once."

def validate_line(text):
    """Gate: one sentence, 1-199 characters, no padding, no newlines."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("line must be non-blank text")
    if not 1 <= len(text) <= 199:
        raise ValueError("line must be 1-199 characters, got %d" % len(text))
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("line must be a single line with no surrounding space")
    if not text.endswith(".") or ". " in text:
        raise ValueError("line must be exactly one sentence")
    return True

def main():
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    validate_line(back)
    assert back == LINE, "round-trip changed the line"
    print(LINE)
    return 0

if __name__ == "__main__":
    sys.exit(main())
