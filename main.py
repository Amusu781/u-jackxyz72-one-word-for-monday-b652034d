#!/usr/bin/env python3
"""One Word for Monday.

Writes a single word to /output/entry.txt: a replacement name for Monday.
The word is the whole entry -- no pitch, no explanation, just the word.
"""

import os
import shutil

WORD = "Takeoff"


def main():
    os.makedirs("/output", exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
