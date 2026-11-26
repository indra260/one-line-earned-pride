"""One Line of Earned Pride -- make.fun entry.

Writes a single line of quiet, earned pride to /output/entry.txt:
a night-shift mother watches her daughter read a street sign aloud
for the first time, and keeps walking as if her heart is not running.
The line is a single constant: no input is read, nothing is generated
at run time, so two runs always produce byte-identical output.
"""

import os
import sys

ENTRY_TEXT = (
    "After eleven years of night shifts, Rosa watched her daughter sound out "
    "the street sign \u2014 slowly, then all at once \u2014 and kept walking "
    "like her heart wasn't running."
)

MIN_CHARS = 1
MAX_CHARS = 240


def main() -> int:
    """Validate the line against the competition gate, then write it."""
    text = ENTRY_TEXT
    if not text.strip() or not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(
            "entry out of gate: %d chars (must be %d-%d)"
            % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
