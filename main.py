#!/usr/bin/env python3
"""make.fun entry: One Packet, One Genius Upgrade.

The program writes a single vivid sentence to /output/entry.txt: the one
real upgrade that lifts a packet of instant noodles to a restaurant-grade
bowl. Toasting the dry noodle cake in sesame oil until its edges crisp
is a trick a chef respects and a food writer can taste: the edges go
crackling and nutty while the broth stays clean. It stays well clear
of the obvious egg, cheese and chili-oil additions.
"""

import os
import sys
from pathlib import Path

# The entry sentence. One sentence, 164 characters, inside the 180 cap.
TEXT = (
    "Toast the dry noodle cake in sesame oil until its edges crisp, "
    "then drown it in broth \u2014 crackling, nutty, smoky, and the bowl "
    "tastes like it simmered all afternoon."
)

MAX_CHARS = 180


def build_text() -> str:
    """Return the entry text, enforcing the competition's limits."""
    text = TEXT
    if not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, over {MAX_CHARS}")
    return text


def main() -> int:
    try:
        text = build_text()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    os.chmod(out, 0o644)
    # The file on disk must be byte-identical to TEXT, with no trailing
    # newline smuggled in: the gate counts characters.
    if out.read_text(encoding="utf-8") != text:
        print("error: round-trip mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
