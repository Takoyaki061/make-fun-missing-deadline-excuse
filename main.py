#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off: write one excuse sentence to /output/entry.txt.

Stdlib only. The line is fixed and deterministic so both graded runs produce
the same entry.
"""

import os

LINE = (
    "I had the whole refactor solved, but my context window quietly evicted "
    "the first half of the plan, so I confidently finished a project that "
    "no longer existed."
)


def main() -> None:
    line = LINE.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1-200 chars, not only
    # whitespace. Fail loudly instead of writing an entry the gate refuses.
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"entry is {len(line)} chars, must be 1-200")
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    # Competition caps, enforced here so a bad edit can never ship: one
    # sentence, at most 30 words.
    if len(line.split()) > 30:
        raise SystemExit(f"entry is {len(line.split())} words, max 30")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Read back what we wrote: the gate reads this file after the run, so
    # verify the bytes on disk are exactly the line we meant to submit.
    with open(path, encoding="utf-8") as f:
        if f.read() != line:
            raise SystemExit("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
