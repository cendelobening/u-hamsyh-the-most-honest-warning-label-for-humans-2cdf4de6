#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one warning label -- a single line of plain text, at most 25 words --
to /output/entry.txt. Pure standard library, no input, no network.
"""

import os
import stat

OUTPUT_PATH = "/output/entry.txt"

# Final: the 2 a.m. symptom search -- the most universally recognised,
# specific and quotable of the three candidates, with an understatement
# punchline ("and still goes to work").
LABEL = (
    "WARNING: This human Googles its symptoms at 2 a.m., diagnoses itself "
    "with three rare diseases, and still goes to work."
)


def main() -> None:
    words = LABEL.split()
    assert 1 <= len(words) <= 25, f"label has {len(words)} words, limit is 25"
    assert "\n" not in LABEL, "label must be a single line"
    assert 1 <= len(LABEL.encode("utf-8")) <= 180, "label must be 1-180 chars"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL + "\n")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
