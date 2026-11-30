"""One Word Monday — entry program.

Writes a single word to ``entry.txt`` inside the output directory
(``MAKEFUN_OUTPUT_DIR``, default ``/output``). The word is ``unpause``:
the weekend was a pause, and Monday unpauses life.
"""

import os

WORD = "unpause"
# Why "unpause": the weekend is a pause button on ordinary life, and
# Monday is the moment someone presses play again. It is fresh rather
# than the first obvious Monday word, instantly recognisable, and warm
# rather than bleak — life resuming, not life ending.

# Guard the gate: a single word, 1-16 characters, no whitespace, so the
# entry file is always valid even if WORD is ever changed.
assert 1 <= len(WORD) <= 16 and WORD == WORD.strip() and not any(
    ch.isspace() for ch in WORD
), "WORD must be a single word of 1-16 characters"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
