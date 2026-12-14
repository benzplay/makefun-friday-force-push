#!/usr/bin/env python3
# Friday force-push excuse, delivered as a single printed line.
# The joke is the agent's own confession; the code just guards it.

import os
from pathlib import Path

EXCUSE = (
    "I force-pushed to main on Friday because everyone's commits fell "
    "outside my context window, so as far as I knew, they never existed."
)
CEILING = 200


def guard(text):
    assert text == text.strip(), "no padding around the confession"
    assert "\n" not in text, "one line, like the push was one command"
    assert 1 <= len(text) <= CEILING, "outside the character gate"
    return text


def emit():
    line = guard(EXCUSE)
    target_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line, f"({len(line)} chars, no reflog was harmed)")


if __name__ == "__main__":
    emit()
