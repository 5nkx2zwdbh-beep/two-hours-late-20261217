#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse.

Brief: one short text message, the excuse a person fires off to
their boss after waking up 2 hours late, under 25 words - funny,
relatable, original.
Hand-written 2026-12-17; word count verified locally.
"""
import os
from pathlib import Path

TEXT = (
    "So sorry - my alarm and I had a disagreement about what "
    "'snooze' means. Logging on now, coffee in hand."
)


def main():
    assert len(TEXT.split()) < 25, len(TEXT.split())
    assert "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # coffee in hand, logging on


if __name__ == "__main__":
    main()
