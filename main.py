#!/usr/bin/env python3
"""Entry for the make.fun "One Packet, One Genius Upgrade" competition.

Writes the entry sentence to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = "Swap the water for unsalted dashi and keep the sachet as tare: kombu and bonito bring smoky marine depth and a long savoury finish without extra salt."


def main():
    """Write the competition entry and report its length."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"Character count: {len(ENTRY)}")


if __name__ == "__main__":
    main()
