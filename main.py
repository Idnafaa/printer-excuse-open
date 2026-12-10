#!/usr/bin/env python3
"""The Printer Excuse Open entry.

Candidates considered while writing this:
1. The printer sensed your deadline, panicked, and is now pretending
   to be a very expensive paperweight until the meeting starts.
2. It printed the test page flawlessly, because even the printer
   knows nobody's job depends on a test page.
3. The printer is not broken; it is staging a sit-in until someone
   replaces the cyan cartridge it has begged about since 2019.
4. Sorry, the printer only prints when nothing matters: your urgent
   document triggered its one reliable feature, suspense.
5. The printer read your document, saw the words "final version",
   and knew another final version was on its way.

Candidate 2 wins: it is specific, instantly recognisable to anyone
who has watched a test page sail out minutes before a real document
jammed, and the punchline lands in one breath.
"""

import os
from pathlib import Path

EXCUSE = (
    "It printed the test page flawlessly, because even the printer "
    "knows nobody's job depends on a test page."
)


def output_directory() -> Path:
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    # The gate accepts 1 to 160 characters of UTF-8 text.
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
