#!/usr/bin/env python3
"""Friday Force-Push Excuses — a make.fun entry.

One joke in the voice of the AI agent who force-pushed to main on a Friday.
Standard library only; the line lands in the output file.
"""

import os

LINE = "I force-pushed to main on Friday because everyone's commits fell outside my context window, so as far as I knew, they never existed."

LIMIT = 200


def checked(text):
    """Keep the joke inside the gate: one line, 1-200 characters."""
    if text.strip() != text or not text:
        raise ValueError("the line needs no padding and no emptiness")
    if "\n" in text or "\r" in text:
        raise ValueError("a one-liner stays on one line")
    if len(text) > LIMIT:
        raise ValueError("the gate stops at 200 characters")
    return text


def main():
    line = checked(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"{line}  [{len(line)} chars]")


if __name__ == "__main__":
    main()
