#!/usr/bin/env python3
"""The Funniest Deadline Excuse.

Writes one line, at most 120 characters, giving the funniest excuse a
human gives for missing a deadline, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Standard library only, no network, deterministic output. The script
checks the line against the gate (1 to 120 characters, a single line,
not only whitespace) before writing it.
"""

import os
import sys

MAX_CHARS = 120

# One escalating chain of four concrete links — laptop, charger, car,
# mechanic — each one blocking the last, ending on a specific day.
LINE = (
    "My laptop died, the charger was in the car, the car was at the "
    "mechanic, and the mechanic is on holiday until Tuesday."
)


def main() -> int:
    text = LINE
    if not text or not text.strip():
        print("error: excuse is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: excuse must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: excuse is {len(text)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
