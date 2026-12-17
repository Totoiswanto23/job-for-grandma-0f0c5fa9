#!/usr/bin/env python3
"""Explain a modern job to grandma in one funny sentence (<=25 words).

The vault analogy does the work: familiar place, invisible twist,
robbers arriving by email.
"""
import os
from pathlib import Path

ENTRY = (
    "Grandma, I'm a cybersecurity analyst: I guard the bank vault, "
    "except it's invisible and the robbers sneak in through email."
)

def main() -> None:
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert 1 <= len(ENTRY) <= 200
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)

if __name__ == "__main__":
    main()
