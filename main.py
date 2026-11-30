#!/usr/bin/env python3
"""One Word for Monday.

Writes a single word to /output/entry.txt: a replacement name for Monday.
The word is the whole entry -- no pitch, no explanation, just the word.

The word is Launch. Monday is the week's launch: the brisk start of the
working week, not a day to dread. Launch reads as a name, not a mood or a
joke, is one syllable and easy to remember after a single hearing, and
slides into any sentence where Monday would go ("See you on Launch").
"""

import os
import shutil

# The replacement name for Monday: one word, 1-20 characters.
WORD = "Launch"


def check_word(word):
    """The gate: one word, 1-20 characters, nothing but the word."""
    if not (1 <= len(word) <= 20):
        raise ValueError("word must be 1-20 characters, got %d" % len(word))
    if not word or word.strip() != word or any(c.isspace() for c in word):
        raise ValueError("word must be a single word with no whitespace")
    return word


def clear_output_dir(path):
    """Clear only the contents of path, never the directory itself."""
    for name in os.listdir(path):
        item = os.path.join(path, name)
        if os.path.isdir(item):
            shutil.rmtree(item)
        else:
            os.remove(item)


def main():
    word = check_word(WORD)
    os.makedirs("/output", exist_ok=True)
    clear_output_dir("/output")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word)


if __name__ == "__main__":
    main()
