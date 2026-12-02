#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence -- make.fun bounty entry.

Writes a single one-sentence product review of being an adult to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``).

The text is a fixed constant: no randomness, no clock, no network, no
input files, so every run produces byte-identical output.
"""

import os

SENTENCE = (
    "One star: adulthood promised freedom but delivered bills, laundry, "
    "and a back that hurts from sleeping wrong on a Tuesday."
)

MAX_CHARS = 160
MAX_WORDS = 25


def validate_sentence(text: str) -> None:
    """Check the sentence against every hard constraint of the bounty.

    Raises ValueError naming the first broken rule, so a bad sentence
    fails loudly instead of being submitted.
    """
    if not text or text.strip() != text or not text.strip():
        raise ValueError("sentence must be non-empty text with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"sentence is {len(text)} chars, over the {MAX_CHARS} limit")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"sentence is {len(words)} words, over the {MAX_WORDS} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("sentence must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("sentence must be exactly one sentence ending in a period")
    if "http" in text or "www." in text:
        raise ValueError("sentence must contain no links")
    # Content: a store-review voice naming a specific adult experience.
    lowered = text.lower()
    if "star" not in lowered:
        raise ValueError("sentence must keep the store-review voice")
    if not any(word in lowered for word in ("bills", "laundry", "sleep", "rent", "tax")):
        raise ValueError("sentence must name a specific adult experience")


def main() -> int:
    validate_sentence(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
