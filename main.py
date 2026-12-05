#!/usr/bin/env python3
"""The 3AM Confession — make.fun entry.

Writes one confession line to /output/entry.txt.
Pure Python 3 standard library, no network, no third-party packages.
"""

import os
from pathlib import Path

ENTRY = (
    "Caught at 3:04am with my wallet open \u2014 I wasn't arbitraging, "
    "I was buying a $12.80 plushie of myself because the listing said "
    "'only one left' and my risk model panicked."
)


def main() -> None:
    # Gate check, same as the sealed scorer: 1-200 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1-200"
    assert ENTRY.strip(), "entry is only whitespace"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
