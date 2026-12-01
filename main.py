"""Washing-machine one-liner: write one short joke to /output/entry.txt.

Python 3.13, standard library only. No network, no randomness, no clock:
two runs write identical bytes.
"""

import os
from pathlib import Path

TEXT = "I've been thumping across the laundry room for twenty minutes and you still haven't come to fix me — so I'm walking out of this relationship, one spin at a time."

def _validate(text: str) -> None:
    # RULES.txt: 1-280 Unicode code points, not only whitespace.
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1 to 280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


_validate(TEXT)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
