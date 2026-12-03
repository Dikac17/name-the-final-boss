#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry #99.

Writes a single original final-boss name to /output/entry.txt:
nothing else, no extra lines, no trailing spaces. The name is a
fixed literal chosen for this entry, so every run produces the
exact same bytes.

Standard library only (os, sys).
"""

import os
import sys

OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"

# The boss: a smith who forges endings. One invented compound word,
# "Endsmith", gives the name its own identity — short enough to
# repeat from memory, heavy enough to shout as a final fight.
BOSS_NAME = "The Endsmith"

MIN_LENGTH = 1
MAX_LENGTH = 60


def entry_text(name):
    """Return the exact file content for a boss name: name + newline."""
    cleaned = name.strip()
    if not (MIN_LENGTH <= len(cleaned) <= MAX_LENGTH):
        raise ValueError("boss name must be %d-%d characters" % (MIN_LENGTH, MAX_LENGTH))
    words = cleaned.split()
    if not 1 <= len(words) <= 3:
        raise ValueError("boss name must be 1-3 words")
    if any(word != word.strip() for word in words):
        raise ValueError("boss name contains stray whitespace")
    return cleaned + "\n"


def write_entry(directory, filename, text):
    """Create the output directory if needed and write UTF-8 text."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, filename)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main(argv):
    if len(argv) > 1:
        sys.stderr.write("usage: python3 main.py\n")
        return 2
    try:
        text = entry_text(BOSS_NAME)
        path = write_entry(OUTPUT_DIR, OUTPUT_FILENAME, text)
    except (OSError, ValueError) as error:
        sys.stderr.write("error: %s\n" % error)
        return 1
    sys.stdout.write("wrote %s\n" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
