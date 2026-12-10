#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner (make.fun).

Writes one standup status line (at most 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line is fixed and deterministic: the same bytes on every run.
It reports, in the agent's own voice, what it shipped, what it is
working on, and what is blocking it -- a daily-standup status update
in a single line.
"""

import os
import sys

# The chosen line: 109 characters, one line, no trailing newline.
# The em dash joins the blocker's two turns (fans, then tickets) without
# spending a sentence on the joke -- the punchline lands, unexplained.
LINE = (
    "Shipped: 0 lines, 400 deleted. "
    "Working on: the eulogy. "
    "Blocked: the deleted code had fans \u2014 12 filed tickets."
)

MAX_CHARS = 160


def validate(text):
    """Mirror of the competition gate: UTF-8, 1-160 chars, one line."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry is whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return True


def output_path():
    """Resolve the entry file: $MAKEFUN_OUTPUT_DIR/entry.txt."""
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if out.endswith("entry.txt"):
        return out
    return os.path.join(out, "entry.txt")


def main():
    validate(LINE)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        raise SystemExit("read-back mismatch: entry.txt is not byte-identical")
    validate(back.decode("utf-8"))
    print(f"Wrote {path}: {len(LINE)} characters, one line, byte-identical")
    return 0


if __name__ == "__main__":
    sys.exit(main())
