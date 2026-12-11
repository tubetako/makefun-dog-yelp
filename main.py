#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You — make.fun entry."""
import os
from pathlib import Path

ENTRY = (
    "4 stars: Staff eats cheese standing at the open fridge at 3 a.m. and "
    "calls my silent stare 'begging,' yet he warms my blanket in the dryer "
    "every Sunday. Would live here again."
)


MAX_CHARS = 199  # gate limit from RULES.txt


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is {MAX_CHARS}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("./output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
