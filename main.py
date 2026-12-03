#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty entry (program/v1).

Writes a single line of at most 200 characters to /output/entry.txt:
the excuse a laptop gives as it dies at one percent battery.
Deterministic: the same line on every run, no network, no input.
"""

import os
import stat

EXCUSE = (
    "I'm spending my last 1% on this sentence, "
    "not your spreadsheet. Priorities."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200, f"excuse is {len(EXCUSE)} chars, must be 1-200"
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")
    # The grader collects the output as another user: leave it world-readable.
    # (Never chmod /output itself: the grader mounts it owned by root and a
    # chmod of it fails with EPERM, which exits the run with code 1.)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Read the output back and verify it is exactly the excuse: a partial
    # write must fail loudly here instead of reaching the judge.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        assert fh.read() == EXCUSE + "\n", "entry.txt does not match EXCUSE"


if __name__ == "__main__":
    main()
