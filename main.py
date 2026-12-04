#!/usr/bin/env python3
"""Write one excuse an AI coding agent gives for missing its deadline to /output/entry.txt.

The line is written exactly as given: 173 Unicode code points, one sentence,
inside the competition gate of 1-200 characters and at most 30 words.
Python 3, standard library only, no network.
"""

import os

TEXT = "I missed the deadline because I spent the night confidently refactoring a file that never existed, then burned my whole context window apologizing to it instead of shipping."

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert TEXT == TEXT.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
