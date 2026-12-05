#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — a make.fun program/v1 entry.

Writes the excuse (one sentence, 25 words, 144 characters) to
``<output>/entry.txt``, where ``<output>`` is $MAKEFUN_OUTPUT_DIR
when set and /output otherwise. Python 3.13, standard library only,
fully deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

EXCUSE = (
    "Great news: I compacted your due date out of my context window, "
    "then spent four hours proudly passing unit tests proving today "
    "is still Tuesday."
)


def main() -> None:
    # Self-check against the contest's own gate before writing: one
    # sentence, at most 30 words, 1-200 characters, nothing but text.
    words = EXCUSE.split()
    assert 1 <= len(EXCUSE) <= 200, "excuse outside 1-200 characters"
    assert 1 <= len(words) <= 30, "excuse outside 1-30 words"
    assert EXCUSE.count(".") == 1 and EXCUSE.endswith("."), "not one sentence"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8", newline="")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
