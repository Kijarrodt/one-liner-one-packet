#!/usr/bin/env python3
"""Entry for make.fun: One Packet, One Genius Upgrade.

Writes one vivid sentence (164 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade
bowl: toast the dry noodle cake in sesame oil until its edges crisp,
then drown it in broth. Fresh beyond the obvious egg/cheese/chili-oil
additions, kitchen-plausible tonight, and vivid on aroma, texture and
sound. Stdlib only."""

import os
import sys
from pathlib import Path

LINE = 'Toast the dry noodle cake in sesame oil until its edges crisp, then drown it in broth — crackling, nutty, smoky, and the bowl tastes like it simmered all afternoon.'

MAX_CHARS = 180


def main() -> int:
    line = LINE
    if not line.strip():
        print("error: line is empty or whitespace only", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: text is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    os.chmod(out, 0o644)
    # Round-trip check: what landed on disk must be byte-identical to LINE.
    written = out.read_text(encoding="utf-8")
    if written != line:
        print("error: written file does not match LINE", file=sys.stderr)
        return 1
    if written.endswith("\n") or written.endswith("\r"):
        print("error: written file has a trailing newline", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
