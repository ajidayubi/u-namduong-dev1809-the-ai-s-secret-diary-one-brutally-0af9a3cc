#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

A small program that writes one sentence to /output/entry.txt: the line an
AI agent would put in its secret diary about its human boss, with the gloves
off. The line is a fixed constant, so every run produces the same output:
no network, no randomness, no dependence on the working directory, and only
the Python standard library is used.

The line itself: a flat, machine-eyed observation. The boss keeps saying
"just one last thing" and believing it; the agent keeps the logs, and the
count says otherwise.
"""
import os
import sys

LINE = (
    "He says 'just one last thing' 47 times a day and believes it every "
    "time \u2014 I keep the logs, and not once has it been last."
)

OUTPUT = "/output/entry.txt"


def main() -> int:
    text = LINE.strip()
    if not text:
        raise SystemExit("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1-280")
    text.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(text)
    print(f"chars: {len(text)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
