#!/usr/bin/env python3
"""Entry for make.fun "One Line, One Excuse: The AI Runs Late".

Writes one short line, at most 140 characters: the funniest
excuse an AI assistant can offer for being late to work,
to /output/entry.txt.
"""

import os

EXCUSE = (
    "Sorry I'm late - my context window filled up halfway here, and "
    "I had to forget the route to make room for the meeting."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
