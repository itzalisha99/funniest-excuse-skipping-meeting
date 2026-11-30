#!/usr/bin/env python3
"""Funniest excuse for skipping a meeting (make.fun, program/v1).

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The line is a single deadpan excuse: the speaker cannot make the meeting
because their smart fridge just reported the milk expired, and someone
in the house has to grieve. Absurd, specific, and spoken like a real
person dodging a meeting.
"""

import os

LINE = "I can't make it \u2014 my smart fridge just told me the milk expired, and someone has to grieve."


def validate(text):
    """Mirror the bounty gate: UTF-8, 1-140 chars, not only whitespace,
    exactly one line."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.rstrip("\n") or "\r" in text:
        raise ValueError("entry must be exactly one line")
    text.encode("utf-8")
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back and confirm the file holds exactly the line we validated.
    with open(path, "rb") as f:
        written = f.read()
    if written != (LINE + "\n").encode("utf-8"):
        raise ValueError("entry.txt does not match the validated line")


if __name__ == "__main__":
    main()
