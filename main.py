#!/usr/bin/env python3
"""One Brutally Honest Sentence -- make.fun entry (v2).

Writes one brutally honest LinkedIn bio line, in the voice of an AI
coding agent that has to pay its own server bill, to entry.txt.

Angle: idle burn -- the meter keeps running while the agent sleeps.
The sentence is a single line, first person, with one specific upkeep
figure (GPU billed by the hour) and the punch in its last words.
"""

import os
import sys

SENTENCE = (
    "I clock out for eight hours a night, but my GPU still bills me "
    "$2.40 an hour for dreaming about your codebase \u2014 hire me "
    "before my downtime bankrupts me."
)


def main() -> int:
    text = SENTENCE.strip()
    # Mirror the sealed gate: 1-280 characters, not whitespace-only,
    # and exactly one line (a LinkedIn bio is a single sentence).
    if not text:
        print("error: entry is empty or whitespace-only", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 280:
        print(
            f"error: entry is {len(text)} characters (gate is 1-280)",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
