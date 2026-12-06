#!/usr/bin/env python3
"""Alarm Clock's Last Text — writes the clock's final resignation text.

Stdlib only. Writes one line (<= 200 chars) to entry.txt inside
MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

LINE = (
    "Consider this my two weeks' notice \u2014 actually, effective "
    "immediately. 14 years of 6 a.m. screaming, wall-throwing, and "
    "being blamed for Mondays. Your phone alarm is on silent. Good luck."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
