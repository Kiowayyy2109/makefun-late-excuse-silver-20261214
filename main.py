#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes one short, sendable excuse to /output/entry.txt (gate: UTF-8,
1-140 characters). The line: a toddler, one shoe, and the fridge.
Specific enough to belong to someone, believable enough to send.
"""
import os

LINE = (
    "Sorry I'm late \u2014 my toddler hid one shoe in the fridge, "
    "beside the milk, like it was chilling for later. "
    "Found it; running now."
)


def main() -> None:
    # Gate guard: one line, 1-140 characters, never only whitespace.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
