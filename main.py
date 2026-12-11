#!/usr/bin/env python3
"""Entry for make.fun 'Your Session Has Expired: The One-Line Version That Hurts'.

Writes one line to entry.txt (gate: UTF-8, 1-199 chars).
"""
import os

ENTRY = (
    "Your session has expired \u2014 please log in again, and say goodbye to "
    "the three unsaved hours that trusted you."
)


def validate(text: str) -> None:
    """Gate check: non-blank UTF-8 text of at most 199 characters."""
    assert text.strip() and len(text) <= 199, f"gate: {len(text)} chars"


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
