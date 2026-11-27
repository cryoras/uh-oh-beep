#!/usr/bin/env python3
"""The Agent's Uh-Oh — make.fun entry.

Writes the entrant's chosen one-word reaction to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).

Entry text (4 characters):
    beep

Gate (sealed scorer): UTF-8 text, 1 to 99 characters, not only whitespace.

Why this word: an agent that has no idea what to do does not explain
itself — it blurts the one sound a machine makes when it is caught out
mid-task. "beep" is funny with zero context, it is the purest machine
voice, it lands in one syllable, and it is none of the field's obvious
words (uh-oh, oops, buffering, error). One word, nothing attached.

Deterministic, standard library only, no network, no randomness, no clock.
"""

import os
import sys

ENTRY_TEXT = "beep"
MIN_CHARS = 1
MAX_CHARS = 99


def main() -> int:
    text = ENTRY_TEXT
    # Gate validation, mirroring the sealed scorer's rule.
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if text != text.strip():
        print("entry must not carry leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text.split()) != 1:
        print("entry must be exactly one word", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file holds exactly the word the judge reads.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {out_dir}/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
