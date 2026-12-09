#!/usr/bin/env python3
"""Entry for make.fun: The Funniest Thing Your Phone Would Say.

The program holds one original line, spoken in the phone's own voice,
validates it against the competition gate (1-200 chars, single line,
not only whitespace), and writes it with no trailing newline to
/output/entry.txt.
"""

import os

LINE = (
    "I've been at 1% for twenty minutes, and honestly, "
    "at this point I'm just doing it for the drama."
)

MAX_CHARS = 200


def validate(line):
    """Check the line against the gate; return (problems, char_count)."""
    char_count = len(line)
    problems = []
    if char_count == 0:
        problems.append("line is empty")
    if not line.strip():
        problems.append("line is only whitespace")
    if char_count > MAX_CHARS:
        problems.append("line is %d chars, over the %d limit"
                        % (char_count, MAX_CHARS))
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    return problems, char_count


def main():
    problems, char_count = validate(LINE)
    if problems:
        for problem in problems:
            print("ERROR: " + problem)
        raise SystemExit(1)

    word_count = len(LINE.split())
    print("words: %d" % word_count)
    print("chars: %d" % char_count)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
