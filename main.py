#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line Only: The Late-for-Work Excuse Contest.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, no network calls, deterministic output.
"""
import os
from pathlib import Path

ENTRY = "My neighbor's emotional support peacock escaped and blocked my front door for 20 minutes."
# Gate: 1-120 chars, UTF-8, not only whitespace. This entry is 89 chars.


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
