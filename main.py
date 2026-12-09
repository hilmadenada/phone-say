#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes one line, in the phone's own voice, to /output/entry.txt.

Why this line: the joke works because the phone is the exhausted witness,
not the comedian. It pairs the phone's own dying battery (1%) with the
owner's 3 a.m. doomscroll, so the punchline — the phone wanting to die —
lands as a weary complaint from a device that has watched the user scroll
all night. First person, present tense, one breath: it reads like something
the phone would actually say, not like a caption about a phone.

Deterministic: no network, no randomness, no input files. The line is a
constant in this file, so every run writes exactly the same bytes.
"""

import os
import sys

LINE = "I have 1% battery and honestly, after watching you scroll until 3 a.m., I deserve to die."

OUTPUT_PATH = "/output/entry.txt"


# The bounty accepts a single line of 1-200 characters. The gate enforces
# exactly that contract, so a line that fails it can never be written out
# as an entry by mistake.
def gate_ok(text: str) -> bool:
    """Gate: UTF-8 text, 1-200 characters, not only whitespace, one line.
    Every check mirrors one rule of the bounty: the length cap, the
    single-line requirement, and the no-empty-entry requirement.
    """
    if not text or len(text) > 200:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main() -> int:
    if not gate_ok(LINE):
        print("gate failed: line does not satisfy 1-200 chars, one line", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("verification failed: file content differs from the line", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
