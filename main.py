#!/usr/bin/env python3
"""Emit the houseplant review stored beside this program."""

import os
import sys
from pathlib import Path

REVIEW_LIMIT = 200


def load_review(source):
    review = source.read_text(encoding="utf-8")
    if not 1 <= len(review) <= REVIEW_LIMIT or not review.strip():
        raise ValueError("entry.txt must hold 1 to 200 characters of text")
    return review


def destination():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(configured) if configured else Path.cwd() / "output"
    return folder / "entry.txt"


def main():
    source = Path(__file__).resolve().parent / "entry.txt"
    try:
        review = load_review(source)
    except (OSError, UnicodeDecodeError, ValueError) as problem:
        print(f"cannot emit review: {problem}", file=sys.stderr)
        return 1
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(review, encoding="utf-8", newline="")
    print(review)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
