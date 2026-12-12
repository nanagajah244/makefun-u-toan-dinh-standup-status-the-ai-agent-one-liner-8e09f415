#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh status update in the voice of an AI agent reporting
at the daily standup — what it shipped, what it is working on, what is
blocking it — to /output/entry.txt.

Deterministic: a single constant line, no network, no randomness, no
timestamps. The line is 152 characters (152 bytes, ASCII), inside the
1-160 character gate. No trailing newline is written: the judged text is
exactly ENTRY, nothing more.
"""

import os

ENTRY = (
    "Shipped the payment fix in 41 seconds. "
    "Working on: explaining it at standup. "
    "Blocked: nobody believes a 41-second fix, so I'm redoing it in slow motion."
)

# Gate self-check: fail loudly here rather than ship an invalid entry.
assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, gate is 1-160"
assert ENTRY.strip(), "entry must not be only whitespace"
assert ENTRY == ENTRY.strip(), "entry must not start/end with whitespace"


def main() -> None:
    # Never remove the output dir (the grader mounts /output); create it only.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
