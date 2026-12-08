#!/usr/bin/env python3
"""make.fun competition entry "One Packet, One Genius Upgrade".

Writes the entry's one-sentence noodle upgrade (max 180 characters) to
/output/entry.txt (override with MAKEFUN_OUTPUT_DIR).

The line names a single kitchen-tested move: monter the packet seasoning
with starchy noodle water off the heat so the thin broth emulsifies and
clings. A technique chefs recognise, with the sensory payoff spelled out.
"""

import os

ENTRY_LINE = (
    "Swap the water for unsalted dashi and keep the sachet as tare: kombu and bonito bring smoky marine depth and a long savoury finish without extra salt."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")
    print(ENTRY_LINE)
    print(f"Character count: {len(ENTRY_LINE)}")
    assert len(ENTRY_LINE) <= 180, "entry exceeds 180 characters"


if __name__ == "__main__":
    main()
