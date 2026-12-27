#!/usr/bin/env python3
"""Write one ultra-polite rule for the shared office microwave."""

import os
from pathlib import Path

ENTRY = (
    "Thank you ever so much for not hovering at the microwave, Tupperware "
    "in hand: your hopeful stare won't hurry my soup, it's just seasoning "
    "it with anxiety."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"Entry must be 1-160 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line")
    if ENTRY != ENTRY.strip() or "  " in ENTRY:
        raise ValueError("Entry must not have padding or double spaces")
    if not ENTRY.endswith(".") or ENTRY.count(".") != 1:
        raise ValueError("Entry must be exactly one sentence")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
