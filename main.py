#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Reads entry.txt, checks the house gate (1 to 200 characters,
not only whitespace), writes the entry to /output/entry.txt
and prints it. Python 3 standard library only, no network.
"""

import os
import sys

ENTRY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_CHARS = 200


def load_entry() -> str:
    with open(ENTRY_FILE, "r", encoding="utf-8") as f:
        return f.read()


def check_gate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line: the brief allows one sentence only")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d characters, gate is 1-%d" % (len(text), MAX_CHARS)
        )


def write_entry(text: str) -> str:
    output = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output), exist_ok=True)
        with open(output, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        output = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"
        )
        os.makedirs(os.path.dirname(output), exist_ok=True)
        with open(output, "w", encoding="utf-8") as f:
            f.write(text)
        print("wrote %s (local fallback)" % output, file=sys.stderr)
    return output


def verify_written(text: str, output: str) -> None:
    """Re-read the written file and compare it with the entry, so a
    truncated or altered write can never reach the judge unnoticed."""
    with open(output, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError(
            "written file differs from entry (%d vs %d characters)"
            % (len(written), len(text))
        )
    check_gate(written)


def main() -> int:
    text = load_entry()
    try:
        check_gate(text)
        output = write_entry(text)
        verify_written(text, output)
    except ValueError as e:
        print("gate failed: %s" % e, file=sys.stderr)
        return 1

    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
