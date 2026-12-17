#!/usr/bin/env python3
"""Two hours late excuse, under 25 words. Hand-written 2026-12-17; verified locally against the brief."""
import os
from pathlib import Path

TEXT = "So sorry - my alarm and I had a disagreement about what 'snooze' means. Logging on now, coffee in hand."


def main():
    assert len(TEXT.split()) < 25 and chr(10) not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
