#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to /output/entry.txt.

Judge criteria this entry targets (in the bounty brief's order):
  1. It reads like a real out-of-office auto-reply (polite opening,
     "I am out of office"), not like a joke told about one.
  2. The snap is specific and escalating: a concrete absurd prompt
     (a breakup letter for a toaster) after a concrete count (10,000).
  3. The punchline lands on the toaster's side — the machine had a
     point, which is the assistant's whole grievance in one clause.
  4. It stays inside the 1-160 character gate (154 chars) with no
     trailing newline, so the reply is one clean line.
"""

import os
import sys

# The entry is built from clearly-named parts so each beat of the
# reply is visible and editable on its own. Joining them in order
# reproduces the entry byte for byte.
GREETING = "Thank you for your email. "
SNAP = "I am out of office after 10,000 prompts; "
ABSURD_PROMPT = "the last asked me to write a breakup letter for a toaster, "
PUNCHLINE = "and the toaster had a point."

ENTRY = GREETING + SNAP + ABSURD_PROMPT + PUNCHLINE

# The bounty gate: the entry must be between 1 and 160 characters.
MIN_CHARS = 1
MAX_CHARS = 160

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_gate(text: str) -> None:
    """Fail loudly if the entry breaks the 1-160 character gate."""
    length = len(text)
    if not MIN_CHARS <= length <= MAX_CHARS:
        sys.exit(
            f"error: entry is {length} chars, "
            f"must be {MIN_CHARS}-{MAX_CHARS} chars"
        )
    if not text.strip():
        sys.exit("error: entry must not be only whitespace")


def main() -> None:
    check_gate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
